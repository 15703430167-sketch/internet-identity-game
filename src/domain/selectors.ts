import type { ChamberMood, GameState, Stats } from './types';

export function selectChamberMood(stats: Stats): ChamberMood {
  const { R, O, K } = stats;
  if (K >= 55) return 'fever';
  if (R >= 62 && O <= 38) return 'tense';
  if (O >= 62 && R <= 38) return 'calm';
  return 'neutral';
}

export function selectKLevel(stats: Stats): 'normal' | 'high' {
  return stats.K >= 45 ? 'high' : 'normal';
}

export function selectProgressLabel(stepIndex: number, kind: string, id: string): string {
  if (kind === 'opening') return '开局';
  if (kind === 'midEvent') return `事件 · ${id}`;
  if (kind === 'bill') return `议案 · ${id}`;
  if (kind === 'finale') return '终局';
  return '';
}

export function isGameComplete(state: GameState, flowLength: number): boolean {
  return state.stepIndex >= flowLength;
}
