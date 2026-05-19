import type { FlowStep } from './types';

export const FLOW: FlowStep[] = [
  { kind: 'opening', id: 'O01' },
  { kind: 'bill', id: 'A1' },
  { kind: 'bill', id: 'A2' },
  { kind: 'bill', id: 'A3' },
  { kind: 'midEvent', id: 'E1' },
  { kind: 'bill', id: 'A4' },
  { kind: 'bill', id: 'A5' },
  { kind: 'bill', id: 'A6' },
  { kind: 'midEvent', id: 'E2' },
  { kind: 'bill', id: 'A7' },
  { kind: 'bill', id: 'A8' },
  { kind: 'bill', id: 'A9' },
  { kind: 'midEvent', id: 'E3' },
  { kind: 'bill', id: 'A10' },
  { kind: 'bill', id: 'A11' },
  { kind: 'finale', id: 'F01' },
];
