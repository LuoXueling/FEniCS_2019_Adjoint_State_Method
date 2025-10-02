from argparse import ArgumentParser
from src.neoHookean import NeoHookean
from src.neoHookean_topo_opt import NeoHookeanTopoOpt
from src.neoHookean_incompressible import (
    NeoHookeanIncompressible,
    NeoHookeanIncompressibleStaggered,
)
from src.neoHookean_steven import NeoHookeanSteven
import time

parser = ArgumentParser()
parser.add_argument("-c", "--config", type=str, default="config.py")

args = parser.parse_args()
config_path = args.config

problem = NeoHookean(config_path=config_path)
problem.forward()
problem.save()
problem.record_traction_dirichlet()
problem.save_records()
# problem.optimize()
# print(problem.compute_traction_dirichlet())
