#include "historia.hpp"
#include "plano.hpp"
#include "som.hpp"
Historia historia() { registra(); return {.nq = NQ, .clipes = cenas(), .emendas = trocas(), .som = audio::som}; }
