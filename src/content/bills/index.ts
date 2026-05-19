import type { BillStance, BillTag, StepContent } from '../types';

function bill(
  id: string,
  title: string,
  body: string | string[],
  stance: BillStance,
  agree: { R: number; O: number; K?: number },
  oppose: { R: number; O: number; K?: number },
  opts?: {
    hideAbstain?: boolean;
    decretId?: string;
    tags?: BillTag[];
    agreeLabel?: string;
    opposeLabel?: string;
    abstainLabel?: string;
  }
): StepContent {
  const bodies = Array.isArray(body) ? body : [body];
  return {
    id,
    kind: 'bill',
    title,
    body: bodies,
    billStance: stance,
    hideAbstain: opts?.hideAbstain,
    decretId: opts?.decretId,
    tags: opts?.tags,
    choices: [
      {
        id: 'agree',
        label: opts?.agreeLabel ?? '同意',
        effects: [{ type: 'delta', ...agree }],
      },
      {
        id: 'oppose',
        label: opts?.opposeLabel ?? '反对',
        effects: [{ type: 'delta', ...oppose }],
      },
      ...(opts?.hideAbstain
        ? []
        : [
            {
              id: 'abstain' as const,
              label: opts?.abstainLabel ?? '弃权',
              effects: [{ type: 'abstainTick' }],
            },
          ]),
    ],
  };
}

const emergencyJudiciary: BillTag[] = [
  { label: 'Emergency Power', variant: 'emergency' },
  { label: 'Judiciary', variant: 'judiciary' },
];

export const bills: StepContent[] = [
  bill(
    'A1',
    '革命法庭的扩权',
    [
      '鉴于共和国正处于内忧外患之极点，反革命分子之阴谋无孔不入。现提议废除法庭被告之辩护权，并简化证据认定流程。',
      '「正义不应受形式之累，共和之敌唯有死亡方能赎罪。」 —— 提案委员会',
    ],
    'terror',
    { R: 8, O: -8 },
    { R: -8, O: 8 },
    {
      decretId: '0742',
      tags: emergencyJudiciary,
      agreeLabel: '赞成：铁腕镇压',
      opposeLabel: '反对：维护法律',
      abstainLabel: '弃权：审慎观察',
    }
  ),
  bill('A2', '嫌疑公民法', '扩大嫌疑范围，允许预防性逮捕。', 'terror', { R: 7, O: -7, K: 2 }, { R: -7, O: 7, K: -1 }, {
    decretId: '0743',
    tags: emergencyJudiciary,
  }),
  bill('A3', '特派员扩权', '向各省派遣全权代表，执行中央意志。', 'terror', { R: 6, O: -6 }, { R: -6, O: 6 }, {
    decretId: '0744',
    tags: [{ label: 'Executive', variant: 'neutral' }],
  }),
  bill('A4', '程序压缩动议', '缩短辩论与上诉期限。', 'order', { R: 5, O: -5 }, { R: -5, O: 5 }, {
    decretId: '0745',
    tags: [{ label: 'Judiciary', variant: 'judiciary' }],
  }),
  bill('A5', '限价法令', '对基本生活物资实施严格限价。', 'terror', { R: 5, O: -5, K: 1 }, { R: -5, O: 5 }, {
    decretId: '0746',
    tags: [{ label: 'Economic', variant: 'neutral' }],
  }),
  bill('A6', '相互检举条款', '鼓励公民相互揭发。', 'terror', { R: 6, O: -6, K: 3 }, { R: -6, O: 6, K: -2 }, {
    decretId: '0747',
    tags: emergencyJudiciary,
  }),
  bill('A7', '峰值法令（第一读）', '将恐怖措施推向新高。', 'terror', { R: 8, O: -8, K: 4 }, { R: -8, O: 8, K: -3 }, {
    decretId: '0748',
    tags: emergencyJudiciary,
  }),
  bill('A8', '听证程序保留', '是否在极端情况下保留最低听证。', 'order', { R: -4, O: 4 }, { R: 4, O: -4 }, {
    decretId: '0749',
    tags: [{ label: 'Judiciary', variant: 'judiciary' }],
  }),
  bill('A9', '紧急权力延期', '延长非常时期行政权。', 'terror', { R: 5, O: -5 }, { R: -5, O: 5 }, {
    decretId: '0750',
    tags: emergencyJudiciary,
  }),
  bill(
    'A10',
    '强制表决：最高法令',
    '本条不得弃权。你必须公开站队。',
    'terror',
    { R: 10, O: -10, K: 5 },
    { R: -10, O: 10, K: 2 },
    { hideAbstain: true, decretId: '0751', tags: emergencyJudiciary, agreeLabel: '赞成', opposeLabel: '反对' }
  ),
  bill('A11', '战后安排预备条款', '为政权更迭预留法律空间。', 'order', { R: -3, O: 5 }, { R: 3, O: -5 }, {
    decretId: '0752',
    tags: [{ label: 'Transition', variant: 'neutral' }],
  }),
];
