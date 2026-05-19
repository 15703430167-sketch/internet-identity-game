import { Link } from 'react-router-dom';
import { ScreenFrame } from '@/ui/layout/ScreenFrame';
import styles from './SettingsScreen.module.css';

const ITEMS = [
  { id: 'volume', label: '音量', hint: '开发中' },
  { id: 'font', label: '字号', hint: '标准' },
  { id: 'clear', label: '清除进度', hint: '' },
  { id: 'about', label: '关于', hint: 'MVP 0.1' },
];

export function SettingsScreen() {
  const handleClear = () => {
    if (window.confirm('确定清除本地进度？')) {
      localStorage.removeItem('ncg-save');
    }
  };

  return (
    <ScreenFrame>
      <header className={styles.header}>
        <Link to="/" className={styles.back}>
          ← 返回
        </Link>
        <h1 className={styles.title}>设置</h1>
      </header>
      <ul className={styles.list}>
        {ITEMS.map((item) => (
          <li key={item.id}>
            <button
              type="button"
              className={styles.row}
              onClick={item.id === 'clear' ? handleClear : undefined}
            >
              <span>{item.label}</span>
              {item.hint && <span className={styles.hint}>{item.hint}</span>}
            </button>
          </li>
        ))}
      </ul>
    </ScreenFrame>
  );
}
