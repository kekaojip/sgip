#include "historia.hpp"
#include "elenco.hpp"
#include "lugares.hpp"
#include "cenas.hpp"
Historia historia() { elenco(); auto c = cenas(); return {.nq = NQ, .clipes = c, .emendas = {}, .som = nullptr}; }
