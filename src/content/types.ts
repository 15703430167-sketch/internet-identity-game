import type { BillStance, ChoiceId, Effect } from '@/domain/types';

export type FlowStep = {
  kind: 'opening' | 'bill' | 'midEvent' | 'finale';
  id: string;
};

export type BillTag = {
  label: string;
  variant: 'emergency' | 'judiciary' | 'neutral';
};

export type ChoiceDef = {
  id: ChoiceId;
  label: string;
  effects: Effect[];
  feedback?: string;
};

export type StepContent = {
  id: string;
  kind: FlowStep['kind'];
  title: string;
  body: string[];
  billStance?: BillStance;
  hideAbstain?: boolean;
  choices: ChoiceDef[];
  chamberImageKey?: string;
  /** 议案法令编号，展示为 CONVENTION DECREE #xxxx */
  decretId?: string;
  /** 议案分类标签（英文，与 mockup 一致） */
  tags?: BillTag[];
};

export type EndingContent = {
  id: string;
  title: string;
  body: string[];
  imageKey: string;
};
