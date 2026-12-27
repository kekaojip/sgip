#pragma once
#include <som.hpp>
namespace audio {
inline void som(Mesa& M) {
  auto& X = M.X; M.cam = -40; X.amb(norm(vento(5.6, 3, 160, 420)), 0, 165, -36); X.amb(norm(cigarra(4.2, 2)), 0, 125, -40);
  for (int i = 0; i < 18; i++) X(papel(.12, i, 140), 1 + i * 6, -23 + i % 2, .1);
  X(estalo(900, 300, .07), qB + 41, -9); X(baque(.35, 70), qB + 41, -16);
  X(papel(.35, 40, 200), qM + 10, -20, .1); X(zunido(.22, 500, 1900), qM + 32, -17, .2); X(brilho_(), qM + 35, -15, .2); X(baque(.35, 85), qM + 62, -8, .2); X(madeira(170, .25), qM + 62, -12, .2);
  for (int i = 0; i < 4; i++) { X(zunido(.14, 700, 2600, i), qC + i * 9, -13, -.6 + .4 * i); X(baque(.4, 60 + i * 9, i), qC + 4 + i * 9, -6, -.6 + .4 * i); X(caixa_(0, .16, 1, Op{}), qC + 4 + i * 9, -12, -.6 + .4 * i); }
  X(passa(.55, .5, 300, 3600), qC + 34, -11); X(estalo(1400, 500, .06), qD, -5); X(explode(1.1, 3), qD, -9); for (int i = 0; i < 4; i++) { X(timpano(40 + i * 2, .9, 1, Op{}), qD + 10 + i * 8, -6); X(baque(.4, 55, i), qD + 10 + i * 8, -7); }
  X(rolar(1.0, 5, 35, 180), qE, -9); X(crepita(.9, 45, 2), qE + 2, -14); X(explode(1.9, 7), ESTOURO, -3); X(baque(.9, 40), ESTOURO, -4); X(baque(.6, 48), ESTOURO + 14, -6); for (int i = 0; i < 9; i++) X(madeira(170 + 37 * (i % 4), .22, i), ESTOURO + 17 + i * 4 + i % 3, -17 - i % 4, -.6 + .15 * i);
  X(gemido(.35, 80, 1.1, 2, .5), TAMPA - 8, -20); X(baque(.6, 50), TAMPA + 16, -5, .1); X(madeira(120, .4), TAMPA + 16, -9, .1); X(cigarra(1.1, 5), TAMPA + 32, -27);
  X(bolinha(.12), qG + 54, -20, -.4); X(pizz(45, .8, 1, Op{}), qG + 60, -11);
  auto& m = M.musica(15, 0); const char* A[] = {"A3", "C4", "E4", "D4", "C4", "A3", "G3"}; for (int i = 0; i < 7; i++) if (i != 3) m.toca("dedo", banjo, i * .9, A[i], .8, .8, -17); for (int i = 0; i < 3; i++) m.toca("baixo", baixo, i * 2, i % 2 ? "E2" : "A2", .8, .7, -18);
}
}
