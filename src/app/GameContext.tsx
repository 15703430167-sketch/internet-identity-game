import {
  createContext,
  useCallback,
  useContext,
  useMemo,
  useReducer,
  type ReactNode,
} from 'react';
import { gameReducer, type GameAction } from '@/domain/gameReducer';
import type { GameState } from '@/domain/types';
import { createInitialState } from '@/domain/types';

type Ctx = {
  state: GameState;
  dispatch: (action: GameAction) => void;
  startGame: () => void;
  resetGame: () => void;
};

const GameContext = createContext<Ctx | null>(null);

export function GameProvider({ children }: { children: ReactNode }) {
  const [state, dispatch] = useReducer(gameReducer, null, () => createInitialState());

  const startGame = useCallback(() => dispatch({ type: 'START' }), []);
  const resetGame = useCallback(() => dispatch({ type: 'RESET' }), []);

  const value = useMemo(
    () => ({ state, dispatch, startGame, resetGame }),
    [state, startGame, resetGame]
  );

  return <GameContext.Provider value={value}>{children}</GameContext.Provider>;
}

export function useGame() {
  const ctx = useContext(GameContext);
  if (!ctx) throw new Error('useGame must be used within GameProvider');
  return ctx;
}
