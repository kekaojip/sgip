// 《死人围了一夜》音效 + 配乐。时间全用 T(行号, 0..1)，和分镜同一套数
#pragma once
#include <som.hpp>
namespace audio {
inline Som chuihao(double sem) { return norm(madeira(240, .3, sem) + .8 * baque(.22, 90, sem) + .4 * clique(.1, 1500, 6000, .006, sem)); }
inline Som sibilo(double d, double sem) { return norm(pf(branco(d, sem), 900, 4200).cada([](double t) { return .55 + .3 * std::sin(t * 9) * std::sin(t * 3.1) + (std::fmod(t * 1.7, 1.) < .08 ? .7 : 0); })); }   // 收音机沙沙
inline Som gou(double sem) { double d = .20; Som y = onda(d, [](double t) { return 520 * std::exp(-t / .16) + 180; }, [](double p, double t) { double e = sobe(t, .008) * std::exp(-t / .07), s_ = 0; for (int h = 1; h < 9; h++) s_ += sen(p * h) / h * (h == 2 || h == 3 ? 1.6 : 1); return s_ * e; }); return norm(y + .5 * pf(branco(d, sem), 700, 3200).cada([](double t) { return std::exp(-t / .05); })); }
inline Som zumbi(double d, double sem) { return norm(gemido(d, 78 + std::fmod(sem * 13, 30), 1.1, sem, .5) + .45 * pf(branco(d, sem), 300, 1600).cada([=](double t) { double u = t / d; return std::sin(PI * u) * (.5 + .5 * std::sin(2 * PI * 26 * t)); })); }
inline void som(Mesa& M) {
  auto& X = M.X; M.cam = -30; auto t = [](int l, double u = 0) { return ::T(l, u); };
  auto horda = [&](double a, double b, double g, int cada, int sem) { int i = sem; for (double q = a; q < b; q += cada, i++) X(zumbi(1.3 + .25 * (i % 4), i), q, g - (i * 5 % 4), .7 * std::sin(i * 2.1)); };
  auto passos_ = [&](double a, double b, double p, double g, double f = 200) { int i = 0; for (double q = a; q < b; q += p, i++) X(passo(i, f), q, g, i % 2 ? .1 : -.1); };
  auto fogo_ = [&](double a, double b, double g) { X.amb(norm(crepita(4, 70, 3, 9) + .8 * pf(branco(4, 7), 60, 500)), a, b, g); };
  // 环境
  X.amb(norm(vento(6, 1)), 0, t(74), -31); X.amb(norm(vento(6, 4)), t(29), t(44), -26); X.amb(norm(cigarra(3, 2, 5200)), t(26), t(31), -42);
  // 第一幕
  horda(6, t(3), -21, 34, 1); horda(t(3), t(26), -31, 88, 5); { double a = t(1, .46), m = t(2) + (t(2, 1) - t(2)) * .55; for (double q = a; q < t(2); q += 30) X(chuihao(q), q + 3, -12, .1); for (double q = t(2); q < m; q += 30) X(chuihao(q), q + 3, -11, .1); }
  { double a = t(3), b = t(3, 1); X(norm(papel(.9, 2, 40) + madeira(180, .5, 3)), a + 6, -15, -.3); X(madeira(210, .4, 4), a + (b - a) * .62 - 12, -12, -.3); }
  { double s = t(11, .72); X(baque(.7, 48, 2), s + 6, -5, -.2); X(madeira(150, .5, 7), s + 6, -7, -.2); } X(madeira(200, .4, 5), t(12) + 6, -13, -.2); passos_(t(12) + 40, t(12) + 80, 9, -20); { double g = t(12, .74); X(norm(clique(.12, 900, 5000, .01, 2) + tinido(1400, .2)), g + 2, -14, .2); }
  X.amb(sibilo(4, 3), t(19), t(23, .58), -30); X.amb(sibilo(4, 3), t(20), t(21), -25); { double g = t(23, .58); X(norm(estalo(900, 200, .05) + madeira(420, .2, 2)), g, -8, .2); }
  // 院子
  X(motor(7, 24, 2), t(29), -17, -.2); passos_(t(29, .45), t(29, 1) - 10, 7, -17); horda(t(31), t(33), -17, 21, 20); { double s = t(31, .36) + 14; X(norm(bolinha(1.6, 3) + .5 * pf(branco(1.6, 2), 500, 3000)), s, -16, .2); } { double s = t(31, .74) + 9; X(norm(passa(1.0, .12, 150, 2200, 1.1, 3)), s, -5); X(baque(.6, 60, 3), s, -8); fogo_(s, t(44), -24); }
  X(freada(.7, 3), t(32) + 14, -13); X(motor(4, 34, 3), t(32) + 10, -12, .1); X(freada(.6, 5), t(33) - 6, -14, .2); X(madeira(200, .3, 8), t(33) + 8, -14); passos_(t(34), t(34) + 34, 8, -15); { double s = t(35, .34); X(explode(3.0, 2), s, 1); X(baque(1.4, 34, 3), s, 0); X(crepita(3, 90, 5, 1.2), s + 6, -13); }
  horda(t(37), t(44), -16, 19, 40); passos_(t(37), t(38), 8, -15); { double h = t(38) + 14; for (double q : {h, h + 22}) X(baque(.35, 70, q), q, -8), X(madeira(170, .3, q), q, -10); }
  { double s = t(44, .52); X(baque(.8, 50, 4), s, -2); X(madeira(140, .6, 9), s, -4); X(madeira(230, .4, 3), s + 6, -10); } { double s = t(45) + 14; X(baque(.5, 60, 6), s, -5); X(madeira(160, .4, 6), s, -8); } { double s = t(45, .78); X(baque(.28, 85, 7, 1), s, -3); X(clique(.12, 300, 2600, .018, 3), s, -5); }
  // 后半夜
  X(norm(estalo(700, 90, .22)), t(48) + 1, -12); { double s = t(48) + 22; for (double q : {s + 18, s + 42, s + 62, s + 84}) X(madeira(190, .5, q), q, -7, .3), X(baque(.3, 80, q), q, -11, .3); } horda(t(48), t(61), -20, 30, 70);
  X(norm(tinido(900, .3) + madeira(260, .3, 3)), t(49) + 19, -12, -.3); X(baque(.5, 58, 8), t(49) + 32, -8); X(norm(clique(.1, 1200, 6000, .008, 4) + tinido(1800, .15)), t(50) + 26, -10); { double s = t(52, .56); X(tiro(3), s, 1); X(baque(.9, 42, 5), s, -4); }
  passos_(t(53) + 8, t(53) + 60, 16, -18, 140); for (double q : {t(55) + 24, t(55) + 70, t(56) + 30}) X(baque(.35, 66, q), q, -9), X(madeira(180, .3, q), q, -11); X(norm(papel(.6, 3)), t(56) + 10, -16); { double s = t(59, .40); X(madeira(220, .4, 4), s, -8); X(zunido(.4, 700, 200, 3), s + 2, -10); X(baque(.6, 54, 9), s + 30, -5); X(madeira(150, .4, 5), s + 30, -8); horda(s, s + 24, -13, 9, 90); }
  passos_(t(61) + 6, t(62) - 6, 13, -20, 260); { double s = t(64, .30); X(norm(passa(1.4, 1.2, 90, 700, 1, 4, 3)), s - 26, -12); X(pancada(70, 3.0, .5, 3), s + 18, -6); X(zumbi(1.4, 3), t(64, 1) - 40, -8); }
  { double s = t(66, .50); X(madeira(120, .8, 3), s, -7); X(baque(1.0, 40, 3), s + 13, -1); horda(s, t(68, .84), -13, 14, 110); } { double o = t(68) + 8, s = t(68, .32), u = t(68, .52), f = t(68, .84); X(madeira(200, .4, 3), o, -12); X(zumbi(.8, 23), s - 4, -5); X(baque(.4, 70, 4), u, -6); X(baque(.8, 46, 4), f + 5, -3); X(madeira(150, .5, 4), f + 5, -6); }
  for (int l : {70}) for (double u : {.36, .78}) { X(zumbi(1.0, u * 50), t(l, u) - 30, -14); X(tiro(4 + u * 10), t(l, u), 0); X(baque(1.0, 40, 6), t(l, u), -5); X(baque(.4, 60, 7), t(l, u) + 22, -14); }
  { int i = 0; for (double q = t(69); q < t(71, 1); q += 23, i++) X(baque(.3, 62 + i % 3 * 8, i), q, i % 3 ? -21 : -17, .5 * std::sin(i * 1.7)); }
  // 天亮
  for (double q : {t(74, .50), t(74, .50) + 9, t(74, .72), t(74, .72) + 8, t(74, .72) + 17}) X(gou(q), q, -19, .5); X(madeira(210, .4, 4), t(75) + 8, -13); passos_(t(75, .36), t(75, 1), 20, -19, 150); X.amb(norm(vento(6, 9, 400, 1100)), t(74), t(81, .44), -33); X(gou(5), t(76) + 4, -18, -.4);
  X(norm(clique(.1, 1200, 6000, .008, 4) + tinido(1800, .15)), t(80, .62) + 4, -9); { double s = t(81, .44); X(tiro(9), s, 3); X(baque(1.6, 36, 9), s, -2); }
  // 配乐：一秒一拍的低音铺底，只在要紧处推
  auto& m = M.musica(30, 0); auto b = [&](double q) { return q / 30; }; const char* R[] = {"A1", "A1", "F1", "E1"}; const char* H_[] = {"A2 E3", "A2 F3", "F2 C3", "E2 B2"};
  auto base = [&](double q0, double q1, double g) { int i = 0; for (double x = b(q0); x < b(q1) - .5; x += 4, i++) { double d = min(4.4, b(q1) - x + .3); m.toca("cordas", arco, x, R[i % 4], d, como(.7, g, 0, -10).corte(700).at(.9).so(.9)); m.ac("cordas", arco, x + .1, H_[i % 4], d, como(.5, g - 7, 0, -8).corte(1100).at(1.1).so(.9)); } };
  auto pulso = [&](double q0, double q1, double p, double g) { int i = 0; for (double x = b(q0); x < b(q1); x += p, i++) m.toca("perc", bumbo, x, {}, 0, i % 2 ? .55 : .95, g); };
  auto trem = [&](double q0, double q1, const char* c, double g) { m.ac("cordas", arco, b(q0), c, b(q1) - b(q0), como(.6, g, .1, -8).corte(2600).at(1.2).so(.4).trem(11)); };
  base(0, t(29), -13); pulso(t(8), t(11, .72), .75, -20); trem(t(16, .5), t(19), "E4 F4", -24); trem(t(21), t(23, .55), "A3 A#3", -24);
  base(t(29), t(35, .34), -11); pulso(t(29), t(31), .5, -17); pulso(t(31), t(35, .34), .333, -14); trem(t(31), t(35, .34), "E4 F4 B4", -20); m.toca("cordas", arco, b(t(35, .5)), "A1", 5, como(.7, -14).corte(600).at(.8).so(1.5));
  pulso(t(37), t(39), .4, -16); base(t(37), t(41), -12); trem(t(39), t(41), "D#4 E4", -21); m.toca("dedo", piano, b(t(42) + 16), "A1", 5, como(.8, -10, 0, -6)); m.toca("dedo", piano, b(t(42) + 16), "D#2", 5, como(.6, -14, 0, -6));
  base(t(48), t(52, .56), -12); pulso(t(50), t(52, .56), .5, -16); trem(t(50), t(52, .56), "D#4 E4 A#4", -20); for (int i = 0; i < 4; i++) m.toca("dedo", piano, b(t(53)) + 1 + i * 1.5, i % 2 ? "C3" : "E3", 3, como(.45, -17, 0, -6));
  base(t(55), t(59, .4), -13); pulso(t(55), t(59, .4), .6, -18); m.toca("dedo", piano, b(t(59, .6)), "A2", 4, como(.5, -15, 0, -6)); m.toca("dedo", piano, b(t(59, .6)) + 1, "C3", 4, como(.45, -16, 0, -6));
  { const char* N_[] = {"E5", "D#5", "E5", "B4", "D5", "C5", "A4"}; int i = 0; for (double x = b(t(61)) + .3; x < b(t(64, .28)); x += .9, i++) m.toca("cel", celesta, x, N_[i % 7], 1.6, como(.4, -21, .2, -6)); } trem(t(64, .3), t(64, 1), "E3 F3 B3", -15);
  base(t(66), t(68, .84), -11); pulso(t(66, .5), t(68, .84), .333, -14); trem(t(66, .5), t(68, .84), "E4 F4 B4", -20); base(t(69), t(72), -15); m.toca("dedo", piano, b(t(72)) + .2, "A2", 4, como(.5, -13, 0, -6)); m.toca("dedo", piano, b(t(72)) + 1.2, "E3", 4, como(.45, -15, 0, -6));
  { const char* N_[] = {"A3", "C4", "E4", "C4", "F3", "A3", "C4", "A3", "G3", "B3", "D4", "B3"}; int i = 0; for (double x = b(t(74)) + 1; x < b(t(77)); x += .75, i++) m.toca("dedo", piano, x, N_[i % 12], 2.5, como(.42, -18, .1, -6)); } m.ac("cordas", arco, b(t(75)), "A2 E3 C4", b(t(77)) - b(t(75)), como(.5, -20, 0, -7).corte(1600).at(1.5).so(1)); trem(t(78), t(80), "E4 F4", -23);
  m.toca("dedo", piano, b(t(81, .62)), "A1", 3, como(.6, -11, 0, -6));
}
}  // namespace audio
// 只出底，人声另混
// 重跑
