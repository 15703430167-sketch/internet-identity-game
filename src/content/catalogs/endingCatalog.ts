import type { EndingContent } from '../types';
import { ENDING_IMAGE_KEYS } from './assetManifest';

export const ENDING_CATALOG: Record<string, EndingContent> = {
  sacrifice: {
    id: 'sacrifice',
    title: '结局：牺牲品',
    imageKey: ENDING_IMAGE_KEYS.sacrifice,
    body: [
      '多次缺席与高风险终于追上你。名单在夜里更新，你的名字被轻声念出。',
      '你曾以为自己能在恐怖与秩序之间走钢丝，但议会不再等待犹豫的人。',
    ],
  },
  fallen_ally: {
    id: 'fallen_ally',
    title: '结局：与倒台派牵连',
    imageKey: ENDING_IMAGE_KEYS.fallen_ally,
    body: [
      '热月的风向一夜逆转。你过往激进的记录成为指控的材料。',
      '你曾经站在浪潮之巅，如今浪潮转向，将你一并卷走。',
    ],
  },
  thermidor: {
    id: 'thermidor',
    title: '结局：热月侧存活',
    imageKey: ENDING_IMAGE_KEYS.thermidor,
    body: [
      '你在关键表决中保持距离，在恐慌峰值时选择了节制。',
      '政权更迭后，你仍在公会大厅，姓名未出现在处决名单上。',
    ],
  },
  scapegoat: {
    id: 'scapegoat',
    title: '结局：反噬 / 替罪',
    imageKey: ENDING_IMAGE_KEYS.scapegoat,
    body: [
      '你曾在非正式名单上签字，以为换取安全，却留下把柄。',
      '当需要有人承担恐怖时期的责任时，你的名字被摆上台面。',
    ],
  },
  grey_buffer: {
    id: 'grey_buffer',
    title: '结局：灰色缓冲',
    imageKey: ENDING_IMAGE_KEYS.grey_buffer,
    body: [
      '你没有走向任何极端，也未成为任何一方的核心。',
      '逮捕之夜过后，你被盘问、监禁候审——命运悬而未决。',
    ],
  },
};
