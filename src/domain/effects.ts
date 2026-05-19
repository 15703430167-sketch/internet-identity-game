import type { Effect, Stats } from './types';

export function clampStat(value: number): number {
  return Math.max(0, Math.min(100, value));
}

export function applyEffects(stats: Stats, effects: Effect[], choice: string): Stats {
  const next = { ...stats };

  for (const effect of effects) {
    if (effect.type === 'delta') {
      if (effect.R !== undefined) next.R = clampStat(next.R + effect.R);
      if (effect.O !== undefined) next.O = clampStat(next.O + effect.O);
      if (effect.K !== undefined) next.K = clampStat(next.K + effect.K);
    }
    if (effect.type === 'abstainTick' || choice === 'abstain') {
      if (choice === 'abstain') next.W += 1;
    }
  }

  return next;
}
