// 《死人围了一夜》整集分镜。时间全部引用 T(行号, 0..1)，配音回来只换 tempo.hpp
#pragma once
#include "lugares.hpp"
#include "personagens.hpp"
const double KL = .86;   // 横屏：镜头放宽一点
typedef function<void(Mundo&)> Lu; typedef function<void(Quadro&, int)> Ce;
struct Ex { double foco = 0; double ab = .5; vector<Tranco> treme{}; double lente2 = 0; double giro = 0; };
#define CENA [=](Quadro & Q, int q)
#define AT static const Ator
inline vector<Clipe> cenas() {
  elenco_jiu(); vector<Clipe> R;
  Tons n{.csombra = "#241A48", .esc = "#4A4A8A", .luz = "#FFCE90", .ar = {"#3A4890", 14, 90, .35}, .florada = .3, .vinheta = .42};
  Tons k{.csombra = "#1A1640", .esc = "#3A3E88", .luz = "#A8C0FF", .ar = {"#3A4890", 14, 90, .35}, .florada = .26, .vinheta = .52};
  Tons d{.csombra = "#4A3458", .esc = "#7A6A98", .luz = "#FFE6C8", .ar = {"#F0C8B0", 20, 200, .3}, .florada = .3, .vinheta = .28};
  map<char, V3> sol{{'A', {.2, -.7, -.5}}, {'K', {.2, -.7, -.5}}, {'M', {-.25, -.8, -.45}}, {'B', {.3, -.6, -.6}}, {'C', {.2, .7, -.5}}, {'D', {.42, .72, -.42}}, {'G', {.42, .72, -.42}}, {'F', {0, .3, -1}}, {'I', {.2, -.7, -.5}}, {'J', {.2, -.7, -.5}}};
  auto add = [&](const string& nome, char lug, double a, double b, V3 c0, V3 t0, V3 c1, V3 t1, double l, Lu mu, Ce ce, Ex x = {}) {
    Clipe c; c.nome = nome; c.q0 = int(std::lround(a)); c.q1 = int(std::lround(b)) - 1; c.cam = {{double(c.q0), c0, t0, l * KL, x.giro}, {double(c.q1), c1, t1, (x.lente2 ? x.lente2 : l) * KL, x.giro}}; c.sol = sol[lug]; c.tons = lug == 'K' || lug == 'J' ? k : lug == 'M' || lug == 'D' || lug == 'G' ? d : n; if (x.foco) c.fo = {{a, x.foco}, {b, x.foco}}; double ab = x.ab; c.ab = [ab](double) { return ab; }; c.treme = x.treme; c.mundo = std::move(mu); c.cena = std::move(ce); R.push_back(std::move(c)); };
  auto fechada = [](double) { return 0.; }; auto aberta = [](double) { return 1.95; };
  auto gira = [](double q0, double q1, double a, double b) { return [=](double q) { return a + (b - a) * suav(limita((q - q0) / (q1 - q0), 0., 1.)); }; };
  auto A = [](CfgA c) { return Lu([c](Mundo& m) { lugar_A(m, c); }); }; auto B = [](CfgB c) { return Lu([c](Mundo& m) { lugar_B(m, c); }); }; auto I = [](CfgI c) { return Lu([c](Mundo& m) { lugar_I(m, c); }); };
  const NaMao mart = [](Canvas& c, const EmCena& e) { marreta(c, e.D + V2{-.05, .16}, e.D + V2{.10, -.40}, .30, "#6A727E"); };
  const V3 NI(.92, 1.25, 0), BU(-1.2, .15, 0);      // 你钉窗的位置；窖口
  const auto opni = [] { return Op().U(.62).sem(4); }; const auto opzh = [] { return Op().U(.62).sem(6); };
#include "ato1.hpp"
#include "ato2.hpp"
#include "ato3.hpp"
  return R;
}
inline vector<Emenda> trocas() { return {}; }
