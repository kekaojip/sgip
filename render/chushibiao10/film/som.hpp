#pragma once
#include <som.hpp>
namespace audio {
inline void som(Mesa& M) {
  auto& X = M.X; M.cam = -40; X.amb(norm(vento(11, 3, 160, 420)), 0, 300, -34); X.amb(norm(cigarra(3.4, 2)), 0, 100, -42);
  for (int i = 0; i < 12; i++) X(papel(.12, i, 140), 1 + i * 5, -25 + i % 2, -.1);                                  // 写字
  X(madeira(150, .3), 35, -15, .45); X(madeira(130, .3), 40, -13, .45);                                             // 棺材里有动静
  X(gemido(.7, 70, 1.1, 2, .5), 44, -15, .5); X(rolar(.7, 3, 60, 240), 44, -14, .5); X(baque(.6, 46), 64, -9, .6);     // 棺盖滑开、落地
  for (int i = 0; i < 4; i++) X(passo(i + 4, 170), 77 + i * 7, -14, .45 - i * .08);
  for (int i = 0; i < 4; i++) X(papel(.10, 30 + i, 150), 106 + i * 5, -23, .1);
  X(zunido(.25, 500, 1700), 126, -18, .5); X(estalo(300, 700, .08), 140, -20); X(papel(.95, 9, 260), 142, -8, .1); X(zunido(.8, 380, 1100), 142, -20, .1); X(baque(.3, 90), 168, -13);   // 红笔一划
  X(timpano(43, 1.4, 1, Op{}), 200, -13); X(bolinha(.12), 210, -22, -.3);                                             // 回头看见
  X(freada(.3, 2), 238, -15, -.2); X(boing(.45, 150), 239, -17, -.3); X(baque(.35, 80), 246, -12, -.5);               // 挤开
  for (int i = 0; i < 11; i++) X(papel(.12, 50 + i, 200), 252 + i * 4, -18 + i % 2, .05); X(bolinha(.12), 279, -20, -.5);
  // 拨弦小调：写表时慢悠悠，划掉时停住，换人以后变神气
  auto& m = M.musica(15, 0); const char* A[] = {"A3", "C4", "E4", "D4", "C4", "A3", "G3"}; for (int i = 0; i < 7; i++) if (i != 3) m.toca("dedo", banjo, i, A[i], .8, .8, -16); for (int i = 0; i < 3; i++) m.toca("baixo", baixo, i, i % 2 ? "E2" : "A2", .8, .7, -17);
  m.toca("cordas", arco, 3, "A2", 3.6, .7, -21); m.toca("cordas", arco, 13.4, "E3", 2.2, .6, -23); m.toca("cordas", arco, 13.4, "F3", 2.2, .6, -25);
  auto& z = M.musica(12, 251); const char* B[] = {"A3", "E4", "A4", "G4", "E4", "D4", "E4"}; for (int i = 0; i < 4; i++) { z.toca("dedo", banjo, i, B[i], .5, .95, -13); z.toca("baixo", baixo, i, i % 2 ? "E2" : "A2", .6, .9, -14); z.toca("perc", bumbo, i, Nota{}, 0, .6, -17); if (i < 3) z.toca("dedo", banjo, i + .5, B[i + 3], .4, .8, -16); }
}
}
