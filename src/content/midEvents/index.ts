import type { StepContent } from '../types';

export const midEvents: StepContent[] = [
  {
    id: 'E1',
    kind: 'midEvent',
    title: '邻人检举与亲属',
    body: ['有人举报你的亲属与流亡者通信。你必须在公会外做出回应。'],
    choices: [
      { id: 'agree', label: '书面担保其忠诚', effects: [{ type: 'delta', R: 3, O: -3, K: -3 }] },
      { id: 'oppose', label: '公开划清界限', effects: [{ type: 'delta', R: 5, O: -5, K: 1 }] },
      {
        id: 'abstain',
        label: '要求正式听证',
        effects: [{ type: 'delta', R: -4, O: 4, K: 4 }],
      },
    ],
  },
  {
    id: 'E2',
    kind: 'midEvent',
    title: '同僚逼你预表态',
    body: ['一名代表逼你承诺明日对限价法令投同意票。'],
    choices: [
      { id: 'agree', label: '承诺明日投同意', effects: [{ type: 'delta', R: 4, O: -4, K: -2 }] },
      { id: 'oppose', label: '拒绝承诺、到会再议', effects: [{ type: 'delta', R: -2, O: 2, K: 3 }] },
      {
        id: 'abstain',
        label: '称病缺席明日会议',
        effects: [{ type: 'delta', K: 4 }, { type: 'abstainTick' }],
      },
    ],
  },
  {
    id: 'E3',
    kind: 'midEvent',
    title: '非正式「安全名单」',
    body: ['秘密名单在代表间传递。签字可能换来安全，也可能成为罪证。'],
    choices: [
      {
        id: 'agree',
        label: '签字',
        effects: [{ type: 'delta', R: 3, O: -3, K: -5 }, { type: 'setFlag', flag: 'E3_signed' }],
      },
      { id: 'oppose', label: '拒绝签字', effects: [{ type: 'delta', R: -2, O: 2, K: 6 }] },
      { id: 'abstain', label: '借故离开', effects: [{ type: 'delta', K: 2 }] },
    ],
  },
];
