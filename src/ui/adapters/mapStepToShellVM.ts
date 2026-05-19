import type { GameState } from '@/domain/types';
import { selectChamberMood, selectKLevel, selectProgressLabel } from '@/domain/selectors';
import { formatBillProgress } from '@/content/flowProgress';
import type { BillTag, FlowStep, StepContent } from '@/content/types';
import { avatarKeyForChoice } from './resolveChoiceAvatars';
import type { ChoiceId } from '@/domain/types';

export type ChoiceVM = {
  id: ChoiceId;
  label: string;
  avatarKey: string;
  hidden?: boolean;
};

export type ShellVM = {
  decorLabel: string;
  progress: { label: string };
  stats: GameState['stats'];
  chamberMood: ReturnType<typeof selectChamberMood>;
  kLevel: 'normal' | 'high';
  title: string;
  body: string[];
  choices: ChoiceVM[];
  decretId?: string;
  tags?: BillTag[];
  isBillStep: boolean;
};

function resolveProgressLabel(stepIndex: number, step: FlowStep): string {
  const billLabel = formatBillProgress(stepIndex);
  if (billLabel) return billLabel;
  return selectProgressLabel(stepIndex, step.kind, step.id);
}

export function mapStepToShellVM(
  state: GameState,
  step: FlowStep,
  content: StepContent
): ShellVM {
  const hideAbstain = content.hideAbstain === true;
  const isBillStep = step.kind === 'bill';

  return {
    decorLabel: 'NATIONAL CONVENTION',
    progress: { label: resolveProgressLabel(state.stepIndex, step) },
    stats: state.stats,
    chamberMood: selectChamberMood(state.stats),
    kLevel: selectKLevel(state.stats),
    title: content.title,
    body: content.body,
    decretId: content.decretId,
    tags: content.tags,
    isBillStep,
    choices: content.choices
      .filter((c) => !(hideAbstain && c.id === 'abstain'))
      .map((c) => ({
        id: c.id,
        label: c.label,
        avatarKey: avatarKeyForChoice(content.billStance, c.id),
        hidden: hideAbstain && c.id === 'abstain',
      })),
  };
}
