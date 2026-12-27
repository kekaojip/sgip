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

  auto P = [](const char* n) { return Q0(n); }; X(papel(.95, 9, 260), P("H01") + 17, -9, .1); X(zunido(.8, 380, 1100), P("H01") + 17, -19); X(baque(.3, 90), P("H01") + 43, -13);
  X(bolinha(.12), P("H02") + 21, -20, -.3); X(freada(.3, 2), P("H02") + 49, -14, -.2); X(boing(.45, 150), P("H02") + 50, -16, -.3); X(baque(.35, 80), P("H02") + 57, -11, -.5); for (int i = 0; i < 11; i++) X(papel(.12, 50 + i, 200), P("H03") + 1 + i * 4, -18 + i % 2, .05);
  int j = P("J"); X.amb(norm(cigarra(4.8, 2)), j, j + 150, -38); X(papel(.3, 4, 200), j + 4, -18, -.1); X(madeira(240, .2), j + 118, -10, .2); X(madeira(300, .14), j + 125, -15, .25);
  int k = P("K"); X(zunido(.16, 600, 2200), k + 36, -14); X(baque(.6, 46), k + 42, -3); X(timpano(40, 1.0, 1, Op{}), k + 42, -6); X(pop(), k + 82, -12, .4); for (int i = 0; i < 6; i++) X(estalo(360 + 40 * (i % 2), 700, .06), k + 106 + i * 4, -13, .4 - i * .05); X(boing(.4, 170), k + 128, -15); X(baque(.6, 50), k + 128, -4);
  int l = P("L"); X(gemido(.8, 70, 1.1, 2, .5), l + 34, -16); X(rolar(.8, 3, 60, 240), l + 38, -13); X(explode(1.6, 5), l + 54, -5); X(baque(.9, 42), l + 54, -5); X(baque(.6, 50, 3), l + 68, -6, -.4); X(baque(.6, 48, 4), l + 70, -6, .4);
  int a = P("Ma"); for (int i = 0; i < 4; i++) for (int s = 0; s < 3; s++) { X(clique(.09, 900, 5200, .7, i * 3 + s), a + 22 + i * 34 + s, -7, -.6 + .6 * s); X(baque(.12, 150, s), a + 22 + i * 34 + s, -12, -.6 + .6 * s); }
  X(madeira(420, .2), P("P") + 66, -13, .4); X(pizz(45, .8, 1, Op{}), P("P2") + 64, -11); int q = P("Qa"); X(passa(.5, .5, 300, 3600), q - 6, -10); for (int i = 0; i < 2; i++) { X(baque(.7, 44, i), q + 34 + i * 10, -3); X(timpano(40, 1.2, 1, Op{}), q + 34 + i * 10, -5); } for (int i = 0; i < 9; i++) X(timpano(i % 4 == 0 ? 38 : 43, .5, 1, Op{}), q + i * 9, -11); X(viva(2.4, 4), q + 8, -15);
  int r = P("R1"), r3 = P("R3"); X.amb(norm(vento(9.2, 8, 220, 900)), r, r + 276, -27); for (int i = 0; i < 9; i++) X(bolinha(.10, i), r + 46 + i * 6, -19, -.4); X(gemido(.4, 220, 1.1, 5, .5), r + 58, -24, -.5); X(tinido(1900, .5), P("R2") + 38, -16);
  X.amb(norm(vento(9.8, 9, 220, 900)), r3, r3 + 292, -27); X(tinido(2300, .5), r3 + 54, -22); for (int i = 0; i < 14; i++) X(baforada(.18, i), r3 + 100 + i * 6, -19); X(timpano(33, 2.0, 1, Op{}), r3 + 118, -9); for (int i = 0; i < 7; i++) X(passo(i, 120), r3 + 130 + i * 9, -13); X(explode(1.3, 9), r3 + 188, -9); X(baque(.9, 40), r3 + 188, -6); for (int i = 0; i < 6; i++) X(baforada(.3, 20 + i), r3 + 188 + i * 5, -13, -.6 + .24 * i); X(gente_(1.6, 40, 3), r3 + 206, -16);
  int j2 = P("J2"); X.amb(norm(cigarra(3.8, 4)), j2, j2 + 120, -38); X(papel(.3, 14, 200), j2 + 4, -18, -.1); X(papel(.5, 24, 300), j2 + 62, -15, .4); X(baque(.3, 90), j2 + 74, -13, .4);
  int t1 = P("T1"), t2 = P("T2"), t3 = P("T3"); X.amb(norm(cigarra(7.6, 6)), t1, t1 + 260, -40); for (int i = 0; i < 6; i++) X(madeira(520, .16, i), t1 + 20 + i * 26, -25, .1); X(papel(.35, 60, 320), t2 + 9, -13, .1); X(espanto(.5, 3, 8), t2 + 62, -20, .5); X(madeira(480, .25), t3 + 12, -11); X(tinido(1500, .8), t3 + 41, -13); X(timpano(33, 2.6, 1, Op{}), P("U") + 4, -6); X(sino(52, 2.6), P("U") + 16, -14);

  for (int z : {j, j2}) { auto& w = M.musica(15, z); const char* N[] = {"A3", "C4", "E4", "D4", "C4"}; for (int i = 0; i < 5; i++) w.toca("dedo", banjo, .2 + i * .8, N[i], .8, .75, z == j2 ? -20 : -17); w.toca("baixo", baixo, .2, "A2", .8, .7, -18); }
  auto& mar = M.musica(15, r3); mar.toca("cordas", arco, 2.6, "A2", 3.4, .7, -20); mar.toca("cordas", arco, 4.6, "E3", 3.2, .8, -18); mar.toca("cordas", arco, 6.4, "A3", 2.4, .95, -14); mar.toca("cordas", arco, 6.4, "C4", 2.4, .95, -16); mar.toca("cordas", arco, 6.4, "A2", 2.4, .95, -13);
  auto& mm = M.musica(15, t1); mm.toca("cordas", arco, 0, "A2", 7.4, .6, -23); const char* U[] = {"E4", "D4", "C4", "A3"}; for (int i = 0; i < 4; i++) mm.toca("dedo", banjo, .4 + i * 1.1, U[i], 1.0, .7, -19);
}
}
