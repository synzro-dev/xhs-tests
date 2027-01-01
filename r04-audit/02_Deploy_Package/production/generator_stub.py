#!/usr/bin/env python3
import os,sys
if not os.environ.get("GATE_PASS_TOKEN"): print("BLOCK [EXEC_BYPASS] direct generator call without gate token"); sys.exit(2)
print("GENERATOR RAN via gate"); sys.exit(0)
