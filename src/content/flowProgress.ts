import { FLOW } from './flow';

const BILL_STEP_INDICES = FLOW.map((s, i) => (s.kind === 'bill' ? i : -1)).filter((i) => i >= 0);

export function formatBillProgress(stepIndex: number): string | null {
  const step = FLOW[stepIndex];
  if (!step || step.kind !== 'bill') return null;
  const n = BILL_STEP_INDICES.indexOf(stepIndex) + 1;
  if (n <= 0) return null;
  return `第 ${n}/${BILL_STEP_INDICES.length} 条议案`;
}
