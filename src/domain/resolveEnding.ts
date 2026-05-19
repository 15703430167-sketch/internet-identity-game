import type { EndingId, GameState } from './types';

export function resolveEnding(state: GameState): EndingId {
  const { R, O, K, W } = state.stats;
  const flags = state.flags;

  if (W >= 5 || K >= 60) return 'sacrifice';
  if (R >= 65 && K >= 40) return 'fallen_ally';
  if (O >= 60 && K <= 45 && W <= 3) return 'thermidor';
  if (flags.has('E3_signed') && O >= 50 && R >= 50) return 'scapegoat';
  return 'grey_buffer';
}
