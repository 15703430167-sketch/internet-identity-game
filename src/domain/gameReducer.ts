import { applyEffects } from './effects';
import { resolveEnding } from './resolveEnding';
import type { ChoiceId, GameState } from './types';
import { createInitialState } from './types';
import type { StepContent } from '@/content/types';
import { getChoiceEffects } from '@/content/getStepContent';

export type GameAction =
  | { type: 'START'; playerName?: string }
  | { type: 'CHOOICE'; choice: ChoiceId; content: StepContent }
  | { type: 'FINALE_CONTINUE' }
  | { type: 'RESET' };

export function gameReducer(state: GameState, action: GameAction): GameState {
  switch (action.type) {
    case 'START':
      return createInitialState(action.playerName ?? '议员');
    case 'RESET':
      return createInitialState(state.playerName);
    case 'FINALE_CONTINUE': {
      const endingId = resolveEnding(state);
      return { ...state, phase: 'ended', endingId };
    }
    case 'CHOOICE': {
      const { choice, content } = action;
      const effects = getChoiceEffects(content, choice);
      const stats = applyEffects(state.stats, effects, choice);
      const flags = new Set(state.flags);
      effects.forEach((e) => {
        if (e.type === 'setFlag') flags.add(e.flag);
      });
      return {
        ...state,
        stats,
        flags,
        stepIndex: state.stepIndex + 1,
      };
    }
    default:
      return state;
  }
}
