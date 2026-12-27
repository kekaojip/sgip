#pragma once
#include "personagens.hpp"
inline const vector<pair<string, double>>& TAB() { static const vector<pair<string, double>> T = {
#include "tab.inc"
}; return T; }
inline int DU(const string& n) { for (auto& t : TAB()) if (t.first == n) return int(std::lround(t.second * 30)); erro("sem " + n); }
inline int Q0(const string& n) { int q = 0; for (auto& t : TAB()) { if (t.first == n) return q; q += int(std::lround(t.second * 30)); } if (n == "FIM") return q; erro("sem " + n); }
