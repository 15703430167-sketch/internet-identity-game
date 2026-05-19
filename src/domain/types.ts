export type ChoiceId = 'agree' | 'oppose' | 'abstain';

export type ChamberMood = 'calm' | 'neutral' | 'tense' | 'fever';

export type EndingId =
  | 'sacrifice'
  | 'fallen_ally'
  | 'thermidor'
  | 'scapegoat'
  | 'grey_buffer';

export type BillStance = 'terror' | 'order';

export type GamePhase = 'playing' | 'finale_done' | 'ended';

export type Stats = {
  R: number;
  O: number;
  K: number;
  W: number;
};

export type GameState = {
  stats: Stats;
  flags: Set<string>;
  stepIndex: number;
  phase: GamePhase;
  endingId?: EndingId;
  playerName: string;
};

export type Effect =
  | { type: 'delta'; R?: number; O?: number; K?: number }
  | { type: 'abstainTick' }
  | { type: 'setFlag'; flag: string };

export const INITIAL_STATS: Stats = { R: 50, O: 50, K: 10, W: 0 };

export function createInitialState(playerName = '议员'): GameState {
  return {
    stats: { ...INITIAL_STATS },
    flags: new Set(),
    stepIndex: 0,
    phase: 'playing',
    playerName,
  };
}
