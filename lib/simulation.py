import numpy as np
import time
import matplotlib.pyplot as plt
from numba import njit, prange

from lib.compiled import in_game, on_disk

CARD_TYPE_MAP = {
    'O': 0,  # Other
    'L': 1,  # Land
    'R': 2,  # Ramp
    'B': 3,  # Bomb
    'D': 4   # Draw
}

# Default card_types: every card id is its own type code, so a deck template made
# of type codes (0-4) works as is. For a deck of individual cards, see lib/cards.py.
TYPE_DECK = (0, 1, 2, 3, 4)

# Extra type codes for individual cards with rules of their own
RAMP_LAND = 5   # ramp piece that can be played instead as a tapped land (Tangled Florahedron)
FREE_DRAW = 6   # draw spell without mana cost, castable on any turn (Gitaxian Probe)

# Default card_scry: no card has scry or surveil
NO_SCRY = (0, 0, 0, 0, 0)

@njit(inline='always')
def count_type(hand, hand_size, card_types, code):
    """Number of cards of the given type code in hand[:hand_size]."""
    n = 0
    for j in range(hand_size):
        if card_types[hand[j]] == code:
            n += 1
    return n

@in_game
def leave(hand, hand_size, j):
    """The card hand[j] leaves the hand. Returns the new hand size."""
    for k in range(j, hand_size - 1):
        hand[k] = hand[k + 1]
    return hand_size - 1

@njit(inline='always')
def play_card(hand, hand_size, card_types, code):
    """Remove the first card of the given type code from the hand, if any.
    Returns the new hand size and whether a card was found."""
    for j in range(hand_size):
        if card_types[hand[j]] == code:
            return leave(hand, hand_size, j), True
    return hand_size, False

@njit
def scry(n, hand, hand_size, deck, deck_pos, card_types, gameplan, turn_i, operation_idx, priority):
    """
    Scry or surveil n with the cards the gameplan still misses in mind.

    A Land, Ramp or Bomb is missing if the operations after (turn_i, operation_idx)
    need more of them than there are in hand. Among the n cards on top of the
    deck, the missing ones stay on top, sorted from last to first in the mulligan
    bottoming priority. Every other card goes away: Others, and also types that
    are already covered.

    Cards sent away are skipped by advancing the deck position. It is the same for
    the bottom (scry) and the graveyard (surveil), as the gameplan ends long before
    the deck runs out. Returns the new deck position.
    """
    n = min(n, len(deck) - deck_pos)
    n_keep = 0   # cards that stay: they are put first, and at the end next to the rest of the deck

    for p in range(len(priority) - 1, -1, -1):
        code = priority[p]
        if code != 1 and code != 2 and code != 3:
            continue
        missing = -count_type(hand, hand_size, card_types, code)
        if code == 2:
            missing -= count_type(hand, hand_size, card_types, RAMP_LAND)
        for t in range(turn_i, len(gameplan)):
            for o in range(len(gameplan[t])):
                if (t > turn_i or o > operation_idx) and gameplan[t][o] == code:
                    missing += 1
        for k in range(deck_pos + n_keep, deck_pos + n):
            card = deck[k]
            c = card_types[card]
            if missing > 0 and (c == code or (code == 2 and c == RAMP_LAND)):
                for i in range(k, deck_pos + n_keep, -1):
                    deck[i] = deck[i - 1]
                deck[deck_pos + n_keep] = card
                n_keep += 1
                missing -= 1

    for k in range(n_keep - 1, -1, -1):
        deck[deck_pos + n - n_keep + k] = deck[deck_pos + k]
    return deck_pos + n - n_keep

@njit(inline='always')
def resolve_draw(j, hand, hand_size, deck, deck_pos, card_types,
                 card_scry, gameplan, turn_i, operation_idx, priority):
    """Cast the draw spell hand[j]: it resolves its scry or surveil, if any, and is
    then replaced by the next card of the deck. Returns the new hand size and deck
    position."""
    n_scry = card_scry[hand[j]]
    hand_size = leave(hand, hand_size, j)
    if n_scry > 0:
        deck_pos = scry(n_scry, hand, hand_size, deck, deck_pos, card_types,
                        gameplan, turn_i, operation_idx, priority)
    if deck_pos < len(deck):
        hand[hand_size] = deck[deck_pos]
        hand_size += 1
        deck_pos += 1
    return hand_size, deck_pos

@njit(inline='always')
def cast_draw(hand, hand_size, deck, deck_pos, card_types, code,
              card_scry, gameplan, turn_i, operation_idx, priority):
    """Cast draw spells of the given type code: one for a 1-mana Draw (code 4),
    all of them for FREE_DRAW. The spell with the largest scry or surveil goes
    first. Each one resolves its scry or surveil, if any, and is then replaced by
    the next card of the deck. Returns the new hand size and deck position."""
    while True:
        best = -1
        for j in range(hand_size):
            if card_types[hand[j]] == code and (best < 0 or card_scry[hand[j]] > card_scry[hand[best]]):
                best = j
        if best < 0:
            return hand_size, deck_pos
        hand_size, deck_pos = resolve_draw(best, hand, hand_size, deck, deck_pos, card_types,
                                           card_scry, gameplan, turn_i, operation_idx, priority)
        if code != FREE_DRAW:
            return hand_size, deck_pos

@njit(inline='always')
def shuffle_deck(deck):
    """
    Perform an in-place Fisher-Yates shuffle on a deck array.

    Preferred over np.random.shuffle inside Numba parallel regions because it
    operates entirely within the Numba runtime, using Numba's thread-local PRNG
    state. This guarantees correctness and avoids any Python-side RNG contention
    when called from prange workers.

    Parameters
    ----------
    deck : np.ndarray
        1-D array of card type codes to be shuffled in place.

    Returns
    -------
    None
        The array is modified in place; nothing is returned.
    """
 
    n = len(deck)
    for i in range(n - 1, 0, -1):
        j = np.random.randint(0, i + 1)
        deck[i], deck[j] = deck[j], deck[i]
    
#Mulligan
@njit(inline='always')
def mulligan(base_deck, t_land, t_ramp, t_bomb, t_draw, N_mulligans, priority=(0, 2, 4, 3, 1),
             card_types=TYPE_DECK):
    """
    Perform a London Mulligan procedure to attempt to satisfy minimum card
    requirements for the opening hand.

    Each attempt draws 7 cards fresh from a reshuffled deck. The first mulligan
    is free (no bottoming). From the second mulligan onward, n_bottom = attempt - 1
    cards must be placed on the bottom of the deck before keeping the hand.

    Bottoming respects a two-phase rule:
      1. Required cards (up to t_land Lands, t_ramp Ramp, t_bomb Bombs, t_draw Draw)
         are locked in and protected from being bottomed.
      2. The bottoming priority is applied only to the remaining free cards.

    Example
    -------
    t_land=2, t_ramp=1, t_draw=0, t_bomb=0, attempt=3 (n_bottom=2), hand=(L,L,R,O,O,R,O),
    priority=(O>R>D>B>L):
      - Lock L, L, R as required.
      - Free pool: (O, O, R, O). Bottom 2 by priority → bottom O, O.
      - Final hand: (L, L, R, R, O). Bottom of deck: (..., O, O).

    Parameters
    ----------
    base_deck : np.ndarray
        The initial deck array, one card id per card.
    t_land : int
        Minimum number of Land cards required in the opening hand.
    t_ramp : int
        Minimum number of Ramp cards required in the opening hand.
    t_bomb : int
        Minimum number of Bomb cards required in the opening hand.
    t_draw : int
        Minimum number of Draw cards required in the opening hand.
    N_mulligans : int
        Maximum number of mulligans allowed (0 = no mulligans, keep first hand).
    priority : tuple of int, optional
        Card type order for bottoming, from most to least preferred to bottom.
        Only applied to cards not locked in as required. Default: (0,2,4,3,1),
        i.e. O>R>D>B>L, the best priority found in the notebook.
    card_types : array or tuple of int, optional
        Type code of each card id (0=Other, 1=Land, 2=Ramp, 3=Bomb, 4=Draw,
        5=RAMP_LAND, 6=FREE_DRAW).
        Default: card ids are the type codes themselves.

    Returns
    -------
    deck : np.ndarray
        Deck array after shuffling and bottoming. deck[:hand_size] is the
        opening hand; deck[-n_bottom:] are the bottomed cards (if any).
    hand_size : int
        Number of cards in the opening hand.
    attempt : int
        Number of mulligan attempts performed (0 = kept first hand).
    """

    deck = np.empty_like(base_deck)
    min_cards = t_land + t_ramp + t_bomb + t_draw
    
    # Buffer for bottom card values — at most N_mulligans cards are ever bottomed
    bottom_cards = np.empty(N_mulligans, dtype=np.uint8)
    
    for attempt in range(N_mulligans + 1):

        # --- Determine hand size and number of cards to bottom ---
        if attempt <= 1:
            # attempt=0: first draw, no bottoming
            # attempt=1: first (free) mulligan, still no bottoming
            hand_size = 7
            n_bottom = 0
        else:
            # attempt=2 → bottom 1, keep 6
            # attempt=3 → bottom 2, keep 5  ... etc.
            n_bottom = attempt - 1
            hand_size = 7 - n_bottom

        # --- Stop if the hand would be too small to satisfy requirements ---
        if hand_size < min_cards:
            # Return the last valid deck state; hand_size+1 and attempt-1
            # reflect the previous (last viable) attempt.
            return deck, hand_size + 1, attempt - 1

        # --- Shuffle a fresh copy of the deck ---
        deck[:] = base_deck
        shuffle_deck(deck)

        # --- Apply bottoming if required ---
        if n_bottom > 0:

            # Save the 7-card draw before any in-place modifications
            hand7 = deck[:7].copy()

            # Phase 1: lock in required cards (protect them from being bottomed).
            # Walk the hand in order, satisfying each requirement with the first
            # matching card found. Track which indices are locked.
            is_required = np.zeros(7, dtype=np.bool_) #All false values
            need_land = t_land
            need_ramp = t_ramp
            need_bomb = t_bomb
            need_draw = t_draw

            for k in range(7):
                c = card_types[hand7[k]]
                if c == 1 and need_land > 0:
                    is_required[k] = True
                    need_land -= 1
                elif c == 2 and need_ramp > 0:
                    is_required[k] = True
                    need_ramp -= 1
                elif c == 3 and need_bomb > 0:
                    is_required[k] = True
                    need_bomb -= 1
                elif c == 4 and need_draw > 0:
                    is_required[k] = True
                    need_draw -= 1
                elif c == FREE_DRAW and need_draw > 0:
                    is_required[k] = True
                    need_draw -= 1

            # A RAMP_LAND covers whatever Land or Ramp is still missing
            for k in range(7):
                if card_types[hand7[k]] == RAMP_LAND and need_land + need_ramp > 0:
                    is_required[k] = True
                    if need_land > 0:
                        need_land -= 1
                    else:
                        need_ramp -= 1

            # Phase 2: select n_bottom cards to bottom from the free pool only.
            # Walk the priority tuple; for each priority type, scan the hand for
            # the first free (non-required, not-yet-bottomed) matching card.
            # Track by index to handle duplicate card types correctly.
            # FREE_DRAW goes right after Draw, and RAMP_LAND after both Land and Ramp.
            
            will_bottom = np.zeros(7, dtype=np.bool_)
            n_selected = 0
            
            n_land_ramp = 0  # how many of Land and Ramp the priority has gone through
            for pcard in priority:
                special = -1
                if pcard == 4:
                    special = FREE_DRAW
                elif pcard == 1 or pcard == 2:
                    n_land_ramp += 1
                    if n_land_ramp == 2:
                        special = RAMP_LAND

                for code in (pcard, special):
                    for k in range(7):
                        if n_selected == n_bottom:
                            break
                        if not is_required[k] and not will_bottom[k] and card_types[hand7[k]] == code:
                            will_bottom[k] = True
                            bottom_cards[n_selected] = hand7[k]
                            n_selected += 1

            # Safety fallback: if the free pool was exhausted before n_bottom cards
            # were selected (shouldn't happen with valid deck/requirements), fill
            # remaining slots from any not-yet-selected card.
            if n_selected < n_bottom:
                for k in range(7):
                    if not is_required[k] and not will_bottom[k]:
                        will_bottom[k] = True
                        bottom_cards[n_selected] = hand7[k]
                        n_selected += 1
                        if n_selected == n_bottom:
                            break

            # Phase 3: rebuild deck in a single pass.
            #   [kept hand (7 - n_bottom cards)] | [original tail (deck[7:])] | [bottom cards]
            write_pos = 0
            for k in range(7):
                if not will_bottom[k]:
                    deck[write_pos] = hand7[k]
                    write_pos += 1

            tail_size = deck.size - 7
            for k in range(tail_size):
                deck[write_pos + k] = deck[7 + k]

            for i in range(n_bottom):
                deck[deck.size - n_bottom + i] = bottom_cards[i]

        # --- Evaluate the opening hand ---
        n_land = 0
        n_ramp = 0
        n_bomb = 0
        n_draw = 0
        n_ramp_land = 0

        for k in range(hand_size):
            c = card_types[deck[k]]
            if c == 1:
                n_land += 1
            elif c == 2:
                n_ramp += 1
            elif c == 3:
                n_bomb += 1
            elif c == 4 or c == FREE_DRAW:
                n_draw += 1
            elif c == RAMP_LAND:
                n_ramp_land += 1

        # Each RAMP_LAND can fill one missing Land or Ramp
        if (max(t_land - n_land, 0) + max(t_ramp - n_ramp, 0) <= n_ramp_land and
                n_bomb >= t_bomb and
                n_draw >= t_draw):
            return deck, hand_size, attempt

    # Fallback: return the last attempted hand regardless of whether it meets requirements
    return deck, hand_size, attempt


@on_disk
def play_games(N_sim, base_deck, t_land, t_ramp, t_bomb, t_draw, gameplan,
               N_mulligans, priority=(0, 2, 4, 3, 1), seed=-1, card_types=TYPE_DECK,
               card_scry=NO_SCRY):
    """
    Run a Monte Carlo simulation of multiple games and return the per-game
    results (success, failure turn/operation and mulligans performed).
    `simulate_games` aggregates these; use this function directly when a
    per-game breakdown is needed (e.g. success rate by number of mulligans).
    
    Each simulation applies the mulligan procedure, draws cards per turn, and
    attempts to play required card types according to the gameplan. Draw
    operations (code 4) are optional in any turn: if a Draw card is in hand it is
    cast and replaced by the next card of the deck; if not, the plan continues.
    Failures are tracked by turn and operation.

    Cards with rules of their own (only in decks of individual cards):
      - FREE_DRAW is cast as soon as it is drawn, on any turn.
      - RAMP_LAND is a ramp piece. On turn 1 it can be the land drop instead, and
        then there is no mana for a 1-mana draw spell that turn (it enters
        tapped). It is used as a land when there is no other land in hand, or
        when there is another ramp piece and either fewer than 4 lands or no
        draw spell to cast.
    
    Parameters
    ----------
    N_sim : int
        Number of simulated games.
    base_deck : np.ndarray
        Deck template, one card id per card. By default the ids are type codes
        (0=Other, 1=Land, 2=Ramp, 3=Bomb, 4=Draw); see card_types.
    t_land : int
        Minimum number of Land cards required in the opening hand.
    t_ramp : int
        Minimum number of Ramp cards required in the opening hand.
    t_bomb : int
        Minimum number of Bomb cards required in the opening hand.
    t_draw : int
        Minimum number of Draw cards required in the opening hand.
    gameplan : list of np.ndarray
        Per-turn list of required card types to be played.
    N_mulligans : int
        Maximum number of mulligans allowed.
    priority : tuple of int, optional
        Card priority order for bottoming during extra mulligans, default is
        (0,2,4,3,1) (O>R>D>B>L).
    seed : int, optional
        If >= 0, makes the run reproducible: games are simulated in fixed chunks
        and each chunk seeds its thread's PRNG with seed + chunk index, so the
        result does not depend on the number of threads. Default -1 (no seeding).
    card_types : array or tuple of int, optional
        Type code of each card id, as returned by `lib.cards.load_deck` for a
        deck of individual cards. Default: card ids are the type codes.
    card_scry : array or tuple of int, optional
        Scry or surveil amount of each card id, resolved before its draw (see
        `scry`). Default: none.
    
    Returns
    -------
    successes : np.ndarray (bool)
        True for each game that completes the gameplan.
    fail_turns : np.ndarray (int32)
        Turn index where each failed game failed (-1 if it succeeded).
    fail_ops : np.ndarray (int32)
        Operation index where each failed game failed (-1 if it succeeded).
    mulligan_stats : np.ndarray (int64)
        Number of mulligans performed in each game.
    """  
    
    # --- Input validation ---
    if t_land < 0 or t_ramp < 0 or t_bomb < 0 or t_draw < 0:
        raise ValueError("Opening-hand requirements must be non-negative")
    if t_land + t_ramp + t_bomb + t_draw > 7:
        raise ValueError("Opening-hand requirements add up to more than 7 cards")
    if N_mulligans < 0:
        raise ValueError("N_mulligans must be non-negative")

    max_ops = 1
    for turn_i in range(len(gameplan)):
        if len(gameplan[turn_i]) > max_ops:
            max_ops = len(gameplan[turn_i])

    # --- Arrays to record simulation results ---
    successes = np.zeros(N_sim, dtype=np.bool_) #1 indicates success, 0 indicates failure in each game
    fail_turns = np.full(N_sim, -1, dtype=np.int32) #if failure, indicates the turn in which the plan failed
    fail_ops = np.full(N_sim, -1, dtype=np.int32) #if failed, indicates the operation in which the plan failed
    mulligan_stats = np.full(N_sim, -1, dtype=np.int64) #number of mulligans performed at each game

    # --- Game simulation (parallel, in fixed-size chunks so seeding is reproducible) ---
    chunk = 4096
    n_chunks = (N_sim + chunk - 1) // chunk
    for c in prange(n_chunks):
        if seed >= 0:
            np.random.seed(seed + c)  # seeds the PRNG of the thread running this chunk
        for i in range(c * chunk, min((c + 1) * chunk, N_sim)):
            deck, hand_size, N_mulligan_performed = mulligan(base_deck, t_land, t_ramp, t_bomb, t_draw, N_mulligans, priority, card_types)
            mulligan_stats[i] = N_mulligan_performed #Accumulate statistics about mulligan number

            #Draw all cards that are seen until T4 included
            hand = np.empty(7 + len(gameplan) + 1, dtype=np.uint8)  # 7 opening + 1/turn + 1 spare (Draw spells replace themselves)
            hand[:hand_size] = deck[:hand_size]
            deck_pos = hand_size

            #Default values
            success = True
            fail_turn = -1
            fail_op = -1
        
            for turn_i in range(len(gameplan)): #Turn sequence
            
                # Draw a card at start of turn
                hand[hand_size] = deck[deck_pos]
                hand_size += 1
                deck_pos += 1
                hand_size, deck_pos = cast_draw(hand, hand_size, deck, deck_pos, card_types, FREE_DRAW,
                                                card_scry, gameplan, turn_i, -1, priority)
                land_tapped = False
               
                # Play operations in gameplan
                for operation_idx in range(len(gameplan[turn_i])):
                    card_type = gameplan[turn_i][operation_idx]
                
                    # --- Optional Draw card (any turn) ---
                    if card_type == 4: #draw spell: cast it if there is one in hand
                        if not land_tapped:
                            hand_size, deck_pos = cast_draw(hand, hand_size, deck, deck_pos, card_types, 4,
                                                            card_scry, gameplan, turn_i, operation_idx, priority)
                            # The new card may be a free draw spell
                            hand_size, deck_pos = cast_draw(hand, hand_size, deck, deck_pos, card_types, FREE_DRAW,
                                                            card_scry, gameplan, turn_i, operation_idx, priority)
                        # Optional: skip regardless of whether Draw was found —
                        # absence of a Draw spell is not a failure.
                        continue
                
                    # --- Required card play ---
                    found = False
                    if card_type == 1 and turn_i == 0: #turn-1 land drop: consider RAMP_LAND
                        n_land = count_type(hand, hand_size, card_types, 1)
                        if n_land == 0 or (count_type(hand, hand_size, card_types, 2) > 0 and
                                (n_land < 4 or count_type(hand, hand_size, card_types, 4) == 0)):
                            hand_size, found = play_card(hand, hand_size, card_types, RAMP_LAND)
                            land_tapped = found
                    if not found:
                        hand_size, found = play_card(hand, hand_size, card_types, card_type)
                    if not found and card_type == 2: #no other ramp piece: RAMP_LAND
                        hand_size, found = play_card(hand, hand_size, card_types, RAMP_LAND)
                
                    if not found: #looked for required card and failed -> Gamplan failed
                        success = False
                        fail_turn = turn_i
                        fail_op = operation_idx
                        break  # stop this game
            
                if not success:
                    break

            # Save game results for later analysis
            successes[i] = success
            fail_turns[i] = fail_turn
            fail_ops[i] = fail_op
    
    return successes, fail_turns, fail_ops, mulligan_stats


@njit
def simulate_games(N_sim, base_deck, t_land, t_ramp, t_bomb, t_draw, gameplan,
                   N_mulligans, priority=(0, 2, 4, 3, 1), seed=-1, card_types=TYPE_DECK,
               card_scry=NO_SCRY):
    """
    Run a Monte Carlo simulation of multiple games, evaluating success of a
    predefined per-turn gameplan (see `play_games` for the game rules).

    Parameters are the same as in `play_games`.

    Returns
    -------
    success_rate : float
        Percentage of games that successfully complete the gameplan.
    fail_summary : np.ndarray
        2D array (n_turns, max operations per turn) counting failures by turn
        and operation index.
    mulligan_stats : np.ndarray
        Array recording the number of mulligans performed in each game.
    """
    successes, fail_turns, fail_ops, mulligan_stats = play_games(
        N_sim, base_deck, t_land, t_ramp, t_bomb, t_draw, gameplan, N_mulligans, priority, seed, card_types, card_scry)

    max_ops = 1
    for turn_i in range(len(gameplan)):
        if len(gameplan[turn_i]) > max_ops:
            max_ops = len(gameplan[turn_i])

    # --- Aggregate results ---
    success_rate = np.mean(successes) * 100
    fail_summary = np.zeros((len(gameplan), max_ops), dtype=np.int64)

    for i in range(N_sim):
        if not successes[i]:
            t = fail_turns[i]
            o = fail_ops[i]
            if 0 <= t < len(gameplan) and 0 <= o < max_ops:
                fail_summary[t, o] += 1

    return success_rate, fail_summary, mulligan_stats