import type { ChoiceId, Effect } from '@/domain/types';
import type { FlowStep, StepContent } from './types';
import { FLOW } from './flow';
import { getStepById } from './steps';

export function getCurrentFlowStep(stateStepIndex: number): FlowStep | undefined {
  return FLOW[stateStepIndex];
}

export function getStepContent(step: FlowStep): StepContent | undefined {
  return getStepById(step.id);
}

export function getChoiceEffects(content: StepContent, choice: ChoiceId): Effect[] {
  const found = content.choices.find((c) => c.id === choice);
  return found?.effects ?? [];
}

export { FLOW };
