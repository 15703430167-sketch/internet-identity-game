import { BrowserRouter, Navigate, Route, Routes, useNavigate } from 'react-router-dom';
import { GameProvider, useGame } from './GameContext';
import { GameRunner } from './GameRunner';
import { TitleScreen } from '@/ui/screens/TitleScreen/TitleScreen';
import { SettingsScreen } from '@/ui/screens/SettingsScreen/SettingsScreen';

function TitleRoute() {
  const navigate = useNavigate();
  const { startGame } = useGame();
  return (
    <TitleScreen
      onStart={() => {
        startGame();
        navigate('/play');
      }}
    />
  );
}

function PlayRoute() {
  return <GameRunner />;
}

export function App() {
  return (
    <GameProvider>
      <BrowserRouter>
        <Routes>
          <Route path="/" element={<TitleRoute />} />
          <Route
            path="/play"
            element={
              <PlayRoute />
            }
          />
          <Route path="/settings" element={<SettingsScreen />} />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </BrowserRouter>
    </GameProvider>
  );
}
