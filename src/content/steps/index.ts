import type { StepContent } from '../types';
import { openingO01 } from '../opening/o01';
import { bills } from '../bills';
import { midEvents } from '../midEvents';
import { finaleF01 } from '../finale/f01';

const registry: Record<string, StepContent> = {
  O01: openingO01,
  F01: finaleF01,
  ...Object.fromEntries(bills.map((b) => [b.id, b])),
  ...Object.fromEntries(midEvents.map((e) => [e.id, e])),
};

export function getStepById(id: string): StepContent | undefined {
  return registry[id];
}
