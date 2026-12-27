#pragma once
#include "lugares.hpp"
struct CorCab { string a, b, c, fio, fita; };
const CorCab CABP{"#2C2632", "#4A4256", "#1E1A24", "#7A708A", "#8FA3B0"}, CABB{"#E4DFE6", "#FFFFFF", "#B9B2C2", "#A79FB2", "#8A5A3C"};
/// 束发：发际线、发髻、木簪、碎发
inline void faji(Canvas& c, const Pose& p, const CorCab& K) {
  double m = p.vira * .55; auto fio = [&](Linha L, double w) { traco(c, L, {w, w * 1.1, w * .7, .004}, TR); for (auto& q : L) q.y -= .004; traco(c, L, {w * .62, w * .7, w * .42, .002}, K.a); };
  // 发髻
  c.save(); c.translate(m * .5, 0); cheio(c, cur({{-.15, -.50}, {-.20, -.62}, {-.12, -.76}, {.03, -.79}, {.17, -.72}, {.20, -.60}, {.14, -.50}}, true, 1), F(gl({-.2, -.7}, {.2, -.5}, {K.b, K.a, K.c})), ESP * .8); c.drawPath(cur({{-.12, -.60}, {-.02, -.70}, {.10, -.68}}), S(.012, K.fio, .8)); c.drawPath(cur({{-.06, -.55}, {.04, -.62}, {.13, -.60}}), S(.010, K.fio, .6));
  c.drawLine(-.33, -.585, .34, -.70, S(.060)); c.drawLine(-.33, -.585, .34, -.70, S(.030, "#B07A44")); cheio(c, ret(-.15, -.535, .15, -.475, .025), F(K.fita), ESP * .6); cheio(c, pol(torto({{.12, -.52}, {.30, -.47}, {.36, -.36}, {.27, -.38}, {.22, -.43}, {.10, -.48}}, .005, .03, 2)), F(K.fita), ESP * .55); fio({{.02, -.78}, {.08, -.86}, {.16, -.88}, {.22, -.84}}, .034); fio({{-.10, -.75}, {-.17, -.82}, {-.24, -.82}, {-.29, -.77}}, .030); c.restore();
  // 头顶与发际线
  Linha T = {{-.495, .10}, {-.515, -.10}, {-.45, -.32}, {-.28, -.48}, {0, -.535}, {.28, -.48}, {.45, -.32}, {.515, -.10}, {.495, .10}}, B = {{.445, .05}, {.425, -.09}, {.35 + m * .6, -.20}, {.20 + m, -.27}, {.05 + m, -.30}, {-.03 + m, -.21}, {-.10 + m, -.285}, {-.24 + m, -.245}, {-.36 + m * .6, -.17}, {-.425, -.06}, {-.45, .05}};
  Path q; q.moveTo(T[0]); q = cur(com_volta(T, Linha(B.rbegin(), B.rend())), true, .9); cheio(c, q, F(gl({-.4, -.5}, {.35, 0}, {K.b, K.a, K.c}, {0, .5, 1})), ESP * .85); c.save(); c.clipPath(q); for (double x : {-.34, -.22, -.10, .10, .22, .34}) c.drawPath(cur({{x * .35 + m * .4, -.52}, {x * .8 + m * .7, -.40}, {x * 1.15 + m, -.20}}), S(.011, K.fio, .55)); c.restore();
  // 鬓发和额前两缕
  fio({{-.455, -.04}, {-.475, .16}, {-.445, .36}, {-.475, .56}}, .066); fio({{.455, -.04}, {.480, .18}, {.450, .40}, {.485, .62}}, .066); fio({{-.03 + m, -.25}, {.03 + m, -.17}, {.075 + m, -.09}, {.065 + m, -.01}}, .036);
}
/// 补丁
inline void remendo(Canvas& c, double x, double y, double w, double h, double a, const string& cor) { c.save(); c.translate(x, y); c.rotate(a); cheio(c, pol(torto({{-w, -h}, {w, -h * .9}, {w * .95, h}, {-w * 1.05, h * .92}}, .005, .04, x * 9)), F(cor), .013); auto ponto_ = [&](V2 p, V2 d) { c.drawLine(p.x - d.x, p.y - d.y, p.x + d.x, p.y + d.y, S(.011, "#F4E6C4")); }; for (double u : {-.7, -.23, .23, .7}) { ponto_({u * w, -h}, {0, .020}); ponto_({u * w, h}, {0, .020}); } for (double u : {-.5, .1, .6}) { ponto_({-w, u * h}, {.020, 0}); ponto_({w, u * h}, {.020, 0}); } c.restore(); }
/// 打补丁的交领破袍
inline Roupa pobre(Tecido k = {"#F0C766", "#D9A53C", "#B78028", "#7A4C1A"}, string g1 = "#7C5A8C", string g2 = "#8E6A9E") {
  return [=](Canvas& c, double a, double b, double h, double t, bool costas) {
    tecido(c, b, h, k); double x = t * .7; if (costas) return; cheio(c, pol({{x - .17, -.2}, {x + .17, -.2}, {x + .02, .20 * h}}), F("#EFE6DA"), .016);
    for (double u : {-.30, -.17, .12, .26}) c.drawPath(cur({{u * .55 + x * .4, .50 * h}, {u * .95, .72 * h}, {u * 1.18, 1.02 * h}}), S(.015, k[3], .75)); c.drawPath(cur({{x * .5 + .05, .50 * h}, {.10, .75 * h}, {.19, 1.04 * h}}), S(.020, TR, .9));
    // 领子：左襟压右襟
    cheio(c, pol({{x - .24, -.2}, {x - .12, -.2}, {x + .10, .20 * h}, {x + .03, .27 * h}}), F(g1), .016); cheio(c, pol({{x + .24, -.2}, {x + .12, -.2}, {x - .22, .42 * h}, {x - .10, .46 * h}}), F(g2), .016);
    // 草绳腰带
    cheio(c, pol({{-b * 1.2, .425 * h}, {b * 1.2, .425 * h}, {b * 1.2, .50 * h}, {-b * 1.2, .50 * h}}), F("#A98A58"), .016); for (double u : passos(-.5, .5, .052)) c.drawLine(u, .495 * h, u + .034, .43 * h, S(.012, "#5E4628")); 
    remendo(c, .19, .23 * h, .070, .075, 9, "#6F9AB8"); remendo(c, -.20, .66 * h, .095, .085, -8, "#C2604A"); remendo(c, .24, .84 * h, .080, .070, 12, "#5F9A78");
  };
}
/// 袍摆破口、腰绳结、宽袖
inline V2 dir_(V2 a) { return a * (1 / (tam(a) + 1e-9)); }
inline void barra_rasgada(Canvas& c, const EmCena& e, const string& c1 = "#B98329", const string& c2 = "#C08A2C") { V2 N = e.L(e.d.N), H = e.L(e.d.H); double h = limita(tam(N - H) / .95, .42, 1.6), b = e.s.ch->wb; c.save(); c.translate(N.x, N.y); c.rotate(tombo_de(N - H)); struct K { double x, w, d; }; for (auto& k : {K{-.33, .075, .13}, K{-.20, .07, .07}, K{-.07, .075, .15}, K{.07, .07, .08}, K{.20, .075, .16}, K{.33, .07, .09}}) { double y = h * (1.0 + .045 * (1 - k.x * k.x / (b * b))) - .045; cheio(c, pol(torto({{k.x - k.w, y - .03}, {k.x + k.w, y - .03}, {k.x + k.w * .35, y + k.d}, {k.x - k.w * .1, y + k.d * .7}}, .006, .04, k.x * 20)), F(c1), ESP * .75); c.drawLine(k.x - k.w * .8, y - .035, k.x + k.w * .8, y - .035, S(.05, c2)); }
  c.translate(.10, .465 * h); for (Linha L : {Linha{{0, 0}, {.05, .13}, {.03, .27}, {.07, .38}}, Linha{{0, 0}, {-.05, .10}, {-.04, .21}, {-.08, .29}}}) { traco(c, L, {.052, .050, .046, .052}, TR); traco(c, L, {.028, .028, .024, .030}, "#C2A26A"); } cheio(c, el(0, 0, .050, .043), F("#C2A26A"), ESP * .7); c.restore(); }
inline void manga_larga(Canvas& c, V2 J, V2 P, double lado, double ab, const Tecido& k = {"#F0C766", "#D9A53C", "#A87224", "#7A4C1A"}, const string& barra = "#8E6A9E") { V2 u = dir_(P - J), n{-u.y, u.x}; if (n.y < 0) n = n * -1; V2 a = J - (P - J) * .06, f = P - u * .015; double q = std::fabs(u.x); // 袖口往下坠
  Linha X = {a - n * .080, f - n * .085, f + u * .010 + n * .06, f - u * .02 + n * (.17 + .10 * q), f - u * .13 + n * (.20 + .09 * q), a + u * .10 + n * .13, a + n * .080}; Path s = cur(X, true, .55); cheio(c, s, F(gl(a - n * .1, a + n * .25, {k[0], k[1], k[2]}, {0, .5, 1})), ESP * .85); c.drawPath(cur({a + u * .10 + n * .02, a + u * .20 + n * .10, a + u * .24 + n * .16}), S(.013, k[3], .8)); cheio(c, pol({f - n * .085, f + u * .035 - n * .075, f + u * .045 + n * .06, f + u * .02 + n * (.16 + .10 * q), f - u * .025 + n * (.17 + .10 * q), f - u * .02 + n * .05}), F(barra), .015); double g = graus(std::atan2(u.y, u.x)); mao2(c, P + u * .10, g, .078, ab, lado * (std::cos(rad(g)) >= 0 ? 1 : -1) >= 0 ? 1 : -1); }

const Tecido PANO_M{"#A9BCC6", "#8199A8", "#647C8C", "#3E525F"};
inline void registra() {
  HAT()["faji"] = {0, [](Canvas& c, const Pose& p) { faji(c, p, CABP); }}; HAT()["faji_b"] = {0, [](Canvas& c, const Pose& p) { faji(c, p, CABB); }};
  Personagem p; p.cab = ""; p.chapeu = "faji"; p.roupa = pobre(); p = p.corpo(.265, .400, 1.42, .12); p.sino = true; p.manga = "#D9A53C"; p.calca = "#6E6472"; EL()["qiong"] = p;
  p.chapeu = "faji_b"; p.roupa = pobre(PANO_M, "#54453E", "#6B574C"); p.manga = "#8199A8"; p.calca = "#C9B79C"; p.descalco = true; p = p.corpo(.255, .385, 1.36, .12); p = p.comBarba("#E9E4EC", {"#FFFFFF", "#E4DEE8", "#A79FB2"}); EL()["zhangmen"] = p;
}
inline Path cabelao() { return cur({{-.40, -.25}, {-.46, .16}, {-.38, .52}, {-.30, .92}, {-.18, .86}, {-.06, 1.0}, {.08, .88}, {.20, .98}, {.30, .84}, {.38, .50}, {.46, .16}, {.40, -.25}}, true, .9); }
/// 这只手是不是在身体后面
inline bool atras(const EmCena& e, int k) { auto& g = e.d.bracos[k]; return e.fundo(g.b) * .6 + e.fundo(g.j) * .4 > e.fundo((e.d.N + e.d.H) * .5) + .10; }
inline void moeda2d(Canvas& c, V2 p, double r, double giro) { c.save(); c.translate(p.x, p.y); c.rotate(-14); c.scale(std::max(.25, std::fabs(std::cos(giro))), 1); cheio(c, el(0, 0, r, r), F(gr({-r * .3, -r * .4}, r * 1.7, {"#FFF0A8", "#F0B83C", "#B87A1C"}, {0, .45, 1})), .022); c.drawPath(el(0, 0, r * .80, r * .80), S(.013, "#8E5A14")); cheio(c, ret(-r * .27, -r * .27, r * .27, r * .27), F("#3A2A22"), .012, "#8E5A14"); for (int i = 0; i < 4; i++) { c.rotate(90); c.drawLine(-r * .14, -r * .54, r * .14, -r * .54, S(.018, "#8E5A14")); } c.restore(); }
// ---------- 头顶的境界牌子
inline void placa(Canvas& c, const string& t, double x, double y, double s, double ang, bool ouro, double alfa = 1, int metade = 0) {
  c.save(); c.translate(x, y); c.rotate(ang); c.scale(s); if (metade) { Path m = metade < 0 ? pol({{-200, -90}, {12, -90}, {-14, -40}, {16, -8}, {-10, 30}, {8, 90}, {-200, 90}}) : pol({{200, -90}, {12, -90}, {-14, -40}, {16, -8}, {-10, 30}, {8, 90}, {200, 90}}); c.clipPath(m); }
  c.drawPath(ret(-112, -52, 112, 52, 16), F("#2A1A2E", .30 * alfa)); c.drawPath(ret(-108, -56, 108, 48, 16), F(ouro ? "#8A5A16" : "#5A5562", alfa)); c.drawPath(ret(-104, -54, 104, 42, 14), F(gl({0, -54}, {0, 42}, ouro ? Cores{{"#FFE79A", alfa}, {"#F0B53A", alfa}} : Cores{{"#C9C5D0", alfa}, {"#9A95A4", alfa}}))); c.drawPath(ret(-92, -43, 92, 31, 8), F(ouro ? "#A8301F" : "#5C5866", alfa)); const Fonte& f = fonte_legenda(); double w = f.largura(t, 66); c.drawPath(f.texto(t, -w / 2, 18, 66), F(ouro ? "#FFF3C4" : "#E9E6EE", alfa)); c.restore();
}
constexpr int KA = 66;   // 咔 的那一帧
const V3 PARA{.36, -1.50, 0};
inline const Ator& heroi_A() {
  static const Ator a("qiong", {{0, {-1.75, -.95}}, {27, {PARA.x, PARA.y}}}, {{0, G().r(60)}, {26, G().r(48).fr(10)}, {30, G().fr(46).ag(.62).wD(1).ramp(6)}, {42, G().fr(-6).ag(0).wD(0).D(.62, -.62).E(-.5, .55).r(14).ramp(7)}},
      {{0, "feliz"}, {17, "uau"}, {42, "feliz"}}, 0, 54, Op().U(.60).Lp(1.0).sem(4).pisca(false).liD(MOEDA + V3(-.04, 0, .06)).olhar({{0, nullptr}, {15, MOEDA}, {42, nullptr}}).tras([](Canvas& c, const EmCena& e) { cheio(c, cabelao(), F("#241F2B"), ESP * .85); if (atras(e, 0)) manga_larga(c, e.cE, e.E, -1, .6); if (atras(e, 1)) manga_larga(c, e.cD, e.D, 1, .6); })
      .meio([](Canvas& c, const EmCena& e) { barra_rasgada(c, e); }).frente([](Canvas& c, const EmCena& e) { if (!atras(e, 0)) manga_larga(c, e.cE, e.E, -1, .6); if (e.q >= 40) moeda2d(c, e.D + dir_(e.D - e.cD) * .20, .13, 0); if (!atras(e, 1)) manga_larga(c, e.cD, e.D, 1, e.q >= 38 ? .1 : .8); }).extra([](Pose& p, double) { for (auto& b : p.bracos) b.w = .078, b.mao = 0; }));
  return a;
}
inline const Ator& heroi_B() {
  static const Ator a("qiong", PARA, {{0, G().r(8).D(.62, -.70).E(-.46, .62).inc(-3)}, {KA, G().D(.66, -.30).E(-.62, .30).ag(.10).s(.03).ramp(3)}, {KA + 10, G().D(.52, .05).E(-.42, .86).ag(.02).inc(0).ramp(8)}, {112, G().r(26).ramp(8)}, {134, G().r(4).cab(4).ramp(6)}},
      {{40, "feliz"}, {KA, "susto"}, {KA + 14, Cara("calmo").b("linha")}, {114, Cara("duvida")}, {134, Cara("calmo").b("linha")}}, 54, 150, Op().U(.60).Lp(1.0).sem(4).pisca(false).olhar({{54, nullptr}, {KA, V3(.95, -1.9, 1.7)}, {KA + 26, nullptr}, {108, V3(1.4, -1.2, 1.5)}, {134, nullptr}}).tras([](Canvas& c, const EmCena&) { cheio(c, cabelao(), F("#241F2B"), ESP * .85); })
      .meio([](Canvas& c, const EmCena& e) { barra_rasgada(c, e); }).frente([](Canvas& c, const EmCena& e) { manga_larga(c, e.cE, e.E, -1, .5); moeda2d(c, e.D + dir_(e.D - e.cD) * .20, .13, 0); manga_larga(c, e.cD, e.D, 1, .1); if (e.q > KA + 12) suor(c, e.q, KA + 12, 150, -1); }).extra([](Pose& p, double) { for (auto& b : p.bracos) b.w = .078, b.mao = 0; }));
  return a;
}
inline const Ator& mestre() {
  static const Ator a("zhangmen", {{96, {3.4, -.2}}, {113, {1.42, -1.25}}}, {{96, G().E(-.55, -.55).D(.55, -.55)}, {113, G().r(-30).E(-.66, -.50).D(.66, -.50).fr(10).ramp(4)}, {121, G().E(-.72, -.20).D(.72, -.20).ag(.16).fr(20).ramp(4)}, {128, G().E(-.62, -.62).D(.62, -.62).ag(.02).fr(4).ramp(4)}, {136, G().E(-.74, -.12).D(.74, -.12).ag(.18).fr(22).ramp(4)}, {144, G().E(-.60, -.60).D(.60, -.60).ag(.04).fr(6).ramp(4)}},
      {{96, Cara("grita")}, {128, Cara("medo").b("grito")}}, 96, 150, Op().U(.60).Lp(1.0).sem(9).pisca(false).olhar({{96, V3(PARA.x, PARA.y, 1.7)}}).tras([](Canvas& c, const EmCena& e) { cheio(c, cabelao(), F("#D4CEDA"), ESP * .85); if (atras(e, 0)) manga_larga(c, e.cE, e.E, -1, 1, PANO_M, "#6B574C"); if (atras(e, 1)) manga_larga(c, e.cD, e.D, 1, 1, PANO_M, "#6B574C"); })
      .meio([](Canvas& c, const EmCena& e) { barra_rasgada(c, e, "#647C8C", "#708898"); }).frente([](Canvas& c, const EmCena& e) { if (!atras(e, 0)) manga_larga(c, e.cE, e.E, -1, 1, PANO_M, "#6B574C"); if (!atras(e, 1)) manga_larga(c, e.cD, e.D, 1, 1, PANO_M, "#6B574C"); lagrimas(c, e.q, 112, 150); }).extra([](Pose& p, double) { for (auto& b : p.bracos) b.w = .078, b.mao = 0; }));
  return a;
}
/// 筑基的金光：脚下一圈光，身边往上飘的光点
inline void aura(Quadro& Q, int q, V3 p, double f) { if (f <= 0) return; Visto b = Q.proj(q, p + V3(0, 0, 1.0)); double m = b.f / b.z; Q.brilho(b.p.x, b.p.y, m * .62, "#FFC84A", .34 * f, m * 1.05); static const vector<array<double, 4>> L = [] { Dado r(7); vector<array<double, 4>> l; for (int i = 0; i < 20; i++) l.push_back({r.entre(0, 6.28), r.entre(.35, .75), r.entre(0, 1), r.entre(.5, 1)}); return l; }(); for (auto& k : L) { double t = resto(k[2] + q / 38., 1), a = k[0] + q * .035; Visto v = Q.proj(q, p + V3(std::cos(a) * k[1], std::sin(a) * k[1], t * 2.1)); Q.brilho(v.p.x, v.p.y, m * .035 * k[3], "#FFE38A", f * std::sin(PI * t)); } }
inline double topo_(Quadro& Q, int q, V3 p, double z, double& x) { Visto v = Q.proj(q, p + V3(0, 0, z)); x = v.p.x; return v.p.y; }
inline void cena_A(Quadro& Q, int q) { auto& h = heroi_A(); V3 p = h.onde(q); aura(Q, q, p, 1); pinta(Q, q, h); if (q < 40) { Visto v = Q.proj(q, MOEDA + V3(-.05, 0, .08)); double b = .5 + .5 * std::sin(q * .55); Q.estrela(v.p.x, v.p.y, 14 + 22 * b, "#FFFBE0"); } if (q >= 15 && q < 34) exclama(Q, q, p + V3(-.42, 0, 2.0), 15, "!", "#E8322E", 1, 18);
  auto e = h.quadro(q); double x, y = topo_(Q, q, e.Hc * .60, .74, x); y += 5 * std::sin(q * .2); Q.pinta([&](Canvas& c) { placa(c, "筑基", x, y, .78, 0, true); }); }
inline void cena_B(Quadro& Q, int q) {
  auto& h = heroi_B(); double t = q - KA; if (t < 0) aura(Q, q, PARA, 1); if (t >= 0 && t < 5) { Visto v = Q.proj(q, PARA + V3(0, 0, 1.5)); Q.brilho(v.p.x, v.p.y, 420 + t * 90, "#FFF2C0", .9 * (1 - t / 5)); }
  if (q >= 96) pinta(Q, q, h, mestre()); else pinta(Q, q, h);
  // 金光碎成片
  if (t >= 0 && t < 26) { static const vector<array<double, 5>> L = [] { Dado r(3); vector<array<double, 5>> l; for (int i = 0; i < 26; i++) l.push_back({r.entre(-1, 1), r.entre(-1, .5), r.entre(12, 30), r.entre(-20, 20), r.entre(.7, 1.4)}); return l; }(); Visto v = Q.proj(KA, PARA + V3(0, 0, 1.2)); Q.pinta([&](Canvas& c) { for (auto& k : L) { double x = v.p.x + k[0] * (150 + t * 26 * k[4]), y = v.p.y + k[1] * (300 + t * 12) + 1.5 * t * t, a = min(1., (26 - t) / 10); c.save(); c.translate(x, y); c.rotate(k[3] * t); c.drawPath(pol({{-k[2], k[2] * .5}, {k[2] * .2, -k[2]}, {k[2], k[2] * .3}}), F("#FFD45A", a)); c.drawPath(pol({{-k[2], k[2] * .5}, {k[2] * .2, -k[2]}, {k[2], k[2] * .3}}), S(3, "#8A5A16", a)); c.restore(); } }); }
  auto e = h.quadro(q); double x, y = topo_(Q, q, e.Hc * .60, .74, x);
  Q.pinta([&](Canvas& c) {
    if (t < 0) placa(c, "筑基", x, y + 5 * std::sin(q * .2), .95, 0, true); else if (t < 22) { double a = min(1., (22 - t) / 7), g = 2.1 * t * t - 9 * t; placa(c, "筑基", x - 15 * t, y + g, .95, -5 * t, true, a, -1); placa(c, "筑基", x + 15 * t, y + g, .95, 5 * t, true, a, 1); }
    double u = q - (KA + 9); if (u >= 0) { double k = u < 5 ? std::pow(1 - u / 5, 1) * 620 : -34 * std::exp(-(u - 5) * .28) * std::fabs(std::sin((u - 5) * .55)), r = u < 5 ? 0 : 7 * std::exp(-(u - 5) * .12) * std::cos((u - 5) * .7); placa(c, "炼气", x, y - k, .95, r, false); }
  });
}
