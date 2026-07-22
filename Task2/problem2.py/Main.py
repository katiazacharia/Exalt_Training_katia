# since all modules must share exactly one config instance its obviously the signleton design pattern ,
#  where we only have one object of the class that is shared amoung eveyone

from module_a import run_a
from module_b import run_b

run_a()
run_b()