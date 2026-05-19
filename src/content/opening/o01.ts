import type { StepContent } from '../types';

export const openingO01: StepContent = {
  id: 'O01',
  kind: 'opening',
  title: '路易十六的命运',
  body: [
    '国民公会正在决定是否处死国王。你的第一票将决定你被视为激进还是守旧。',
    '会场里没有人抬头看你，但每个人都在听你将说出的那个词。',
  ],
  choices: [
    {
      id: 'agree',
      label: '赞成处死',
      effects: [{ type: 'delta', R: 10, O: -10 }],
    },
    {
      id: 'oppose',
      label: '反对处死',
      effects: [{ type: 'delta', R: -10, O: 10, K: 5 }],
    },
  ],
};
