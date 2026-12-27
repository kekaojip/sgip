#pragma once
#include "p0.hpp"

inline const vector<pair<string, double>>& TAB() { static const vector<pair<string, double>> T = {
#include "tab.inc"
}; return T; }
inline int DU(const string& n) { for (auto& t : TAB()) if (t.first == n) return int(std::lround(t.second * 30)); erro("sem " + n); }
inline int Q0(const string& n) { int q = qH; for (auto& t : TAB()) { if (t.first == n) return q; q += int(std::lround(t.second * 30)); } if (n == "FIM") return q; erro("sem " + n); }
struct Op3 { double aE = .5, aD = .5; Mao_ antes, meio; double U = .60; bool pisca = true; double apaga = 0; string pes = "passo"; double corta = 1.7; };

inline Ator at_(const string& n, const string& cena, vector<Onde> cam, double Lp, const Gestos& g0, vector<CaraEm> f, vector<OlharEm> ol, Mao_ dep = {}, Op3 x = {}) {
  int a = Q0(cena), n_ = DU(cena); for (auto& k : cam) k.q += a; Gestos g; for (auto& k : g0) g[k.first + a] = k.second; for (auto& k : f) k.q += a; for (auto& k : ol) k.q += a; const Tipo& t = TP(n); double aE = x.aE, aD = x.aD;
  static int S = 0; Op o; o.U(x.U).Lp(Lp).sem(int(n.size()) * 3 + S++ % 17).pisca(x.pisca).olhar(ol).apaga(x.apaga).pes(x.pes).box(Caixa{-2.6, 2.6, -6.2, x.corta}); auto at = [](const EmCena& e, int k) { auto& g = e.d.bracos[k]; return e.fundo(g.b) * .6 + e.fundo(g.j) * .4 > e.fundo((e.d.N + e.d.H) * .5) + .10; };
  o.tras([&t, aE, aD, at](Canvas& c, const EmCena& e) { if (!t.capa.empty()) { double w = std::sin(e.q * .12 + 1) * .06; Path q = cur({{-.30, .44}, {.30, .44}, {.50, 1.1}, {.66 + w, 2.0}, {.40 + w, 2.08}, {.14, 1.98}, {-.14, 2.10}, {-.42 + w, 2.0}, {-.64 + w, 2.06}, {-.50, 1.1}}, true, .7); cheio(c, q, F(gl({-.5, .5}, {.6, 1.6}, {hexa(rgb(t.capa) * 1.12f), t.capa, hexa(rgb(t.capa) * .55f)})), ESP); } if (at(e, 0)) manga_(c, e.cE, e.E, -1, aE, t.v.k, t.v.barra); if (at(e, 1)) manga_(c, e.cD, e.D, 1, aD, t.v.k, t.v.barra); });
  o.frente([&t, aE, aD, at, dep, an = x.antes](Canvas& c, const EmCena& e) { if (an) an(c, e); if (!at(e, 0)) manga_(c, e.cE, e.E, -1, aE, t.v.k, t.v.barra); if (!at(e, 1)) manga_(c, e.cD, e.D, 1, aD, t.v.k, t.v.barra); if (dep) dep(c, e); }).extra([](Pose& p, double) { for (auto& b : p.bracos) b.w = .082, b.mao = 0; }); return Ator(n, Caminho(cam), g, f, a, a + n_, o); }
struct Kf { double u; V3 a, b; double f; };
inline Tons ton(F3 amb, const string& esc, const string& luz, double fl, double vi) { return Tons{.csombra = "#33243E", .esc = esc, .luz = luz, .ar = {"#6A5A8A", 6, 40, .10}, .florada = fl, .vinheta = vi, .amb = amb}; }
inline const Tons T_NOITE = ton({1.04, .99, .93}, "#5E4470", "#FFD89A", .30, .30), T_SECO = ton({1.04, .99, .93}, "#5E4470", "#FFD89A", .2, .16), T_VERDE = ton({.55, .88, .80}, "#203A50", "#A8FFD8", .5, .45), T_AZUL = ton({.78, .88, 1.08}, "#2A3468", "#C8DCFF", .4, .40), T_LISO = ton({1, 1, 1}, "#5E4470", "#FFD89A", .3, 0),
  T_DIA{.csombra = "#4A4478", .esc = "#6E68A8", .luz = "#FFE9C0", .ar = {"#CFE2F4", 22, 260, .60}, .florada = .24, .vinheta = .16}, T_ROMA{.csombra = "#5A3E58", .esc = "#7A5E8A", .luz = "#FFE9C0", .ar = {"#F4E2D0", 10, 60, .12}, .florada = .28, .vinheta = .20};

inline Clipe mk(const string& n, vector<Kf> k, Tons t, double fo0, double fo1, double ap, function<void(Mundo&)> lu, function<void(Quadro&, int, int)> ce, V3 sol = {.3, .5, -.7}, vector<Tranco> tr = {}) { int a = Q0(n), d = DU(n); Clipe c; c.nome = n; c.q0 = a; c.q1 = a + d - 1; for (auto& x : k) c.cam.push_back({a + x.u * d, x.a, x.b, x.f}); c.sol = sol; c.tons = t; c.fo = {{double(a), fo0}, {double(a + d), fo1}}; c.ab = [ap](double) { return ap; }; c.viva = .3; c.mundo = lu; c.cena = [ce, a](Quadro& Q, int q) { ce(Q, q, q - a); }; for (auto x : tr) { x.q += a; c.treme.push_back(x); } return c; }
inline Clipe mk2(const string& n, function<void(Quadro&, int, int)> ce) { return mk(n, {{0, {0, -5, 1}, {0, 0, 1}, 1500}, {1, {.05, -5, 1}, {0, 0, 1}, 1500}}, T_LISO, 5, 5, 0, [](Mundo& m) { m.ceu("ceu4_noite", {}); }, ce); }
inline vector<CaraEm> diz(vector<CaraEm> v, double a, double b, const Cara& base) { return fala_(v, a, b, base); }

inline void busto(Canvas& c, const string& n, double x, double y, double D, const Cara& f, double vira, function<void(Canvas&)> frente = {}, function<void(Canvas&)> tras = {}) { Pose p; p.cara = f.r; p.vira = vira; p.corpo = {0, .50}; p.tras = tras; p.frente = frente; boneco(c, personagem(n), p, x, y, D); }

inline void braco_(Canvas& c, const string& n, double s, V2 cot, V2 mao, double ab = .1) { const Tipo& t = TP(n); tubo3(c, eixo_do({s * .27, .70}, cot, V2{s * .27, .70} * .5 + cot * .5 + V2{s * .05, 0}, .3), {.18, .20, .20}, t.v.k[1], .024); manga_(c, cot, mao, s, ab, t.v.k, t.v.barra); }
inline void folha_(Canvas& c, V2 m, double g, double w, double h, int lin = 5) { c.save(); c.translate(m.x, m.y); c.rotate(g); cheio(c, ret(-w / 2, -h / 2, w / 2, h / 2, .02), F(gl({-w / 2, 0}, {w / 2, 0}, {"#FFF8E4", "#F2E2BC"})), .026); for (int i = 0; i < lin; i++) { double x = w * (.36 - .72 * i / max(1, lin - 1)); c.drawLine(x, -h * .36, x, h * (.34 - .10 * (i % 3)), S(.026, "#4A3A3A", .8)); } c.restore(); }
inline double pulso(double t, double a, double k = .5) { return t < a ? 0 : std::exp(-(t - a) * k); }
