#!/bin/sh
set -eu
exec "${PARI_GP:-gp}" -fq sources/1944/frobenius_11_29_37.gp
