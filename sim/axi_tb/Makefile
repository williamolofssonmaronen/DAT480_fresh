TOPLEVEL_LANG = vhdl
SIM = ghdl

# top-level VHDL module
TOPLEVEL = example

# name of the Python test (without .py)
MODULE = axi_tb

# list all VHDL sources
VHDL_SOURCES = $(shell pwd)/../../rtl/axis_reg.vhd \
               $(shell pwd)/../../rtl/example.vhd \
               $(shell pwd)/../../rtl/generated/patterns_pkg.vhd \
               $(shell pwd)/../../rtl/generated/patterns_top.vhd 

# enable wave output
WAVES = 1
SIM_ARGS=--vcd=waves.vcd

# specify VHDL-2008 standard
GHDL_COMPILE_ARGS += --std=08
GHDL_SIM_ARGS += --std=08

include $(shell cocotb-config --makefiles)/Makefile.sim

