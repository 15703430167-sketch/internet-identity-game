import { useNavigate } from 'react-router-dom';
import type { ChoiceId } from '@/domain/types';
import { FLOW, getCurrentFlowStep, getStepContent } from '@/content/getStepContent';
import { mapStepToShellVM } from '@/ui/adapters/mapStepToShellVM';
import { mapEndingToEndingVM } from '@/ui/adapters/mapEndingToEndingVM';
import { GameShellScreen } from '@/ui/screens/GameShellScreen/GameShellScreen';
import { EndingScreen } from '@/ui/screens/EndingScreen/EndingScreen';
import { useGame } from './GameContext';

export function GameRunner() {
  const navigate = useNavigate();
  const { state, dispatch } = useGame();

  if (state.phase === 'ended' && state.endingId) {
    const vm = mapEndingToEndingVM(state.endingId);
    return (
      <EndingScreen
        vm={vm}
        onReplay={() => {
          dispatch({ type: 'START' });
          navigate('/play');
        }}
        onHome={() => {
          dispatch({ type: 'RESET' });
          navigate('/');
        }}
      />
    );
  }

  const step = getCurrentFlowStep(state.stepIndex);
  if (!step) {
    dispatch({ type: 'FINALE_CONTINUE' });
    return null;
  }

  const content = getStepContent(step);
  if (!content) {
    return <p style={{ padding: 16 }}>内容缺失：{step.id}</p>;
  }

  const vm = mapStepToShellVM(state, step, content);

  const handlePick = (choice: ChoiceId) => {
    if (step.kind === 'finale') {
      dispatch({ type: 'FINALE_CONTINUE' });
      return;
    }
    dispatch({ type: 'CHOOICE', choice, content });
  };

  const variant = step.kind === 'finale' ? 'finale' : 'default';

  if (step.kind === 'finale' && content.choices.length === 1) {
    return (
      <GameShellScreen
        vm={{
          ...vm,
          choices: [{ id: 'agree', label: '继续', avatarKey: 'av_neutral' }],
        }}
        variant="finale"
        onPick={() => dispatch({ type: 'FINALE_CONTINUE' })}
      />
    );
  }

  return <GameShellScreen vm={vm} variant={variant} onPick={handlePick} />;
}
