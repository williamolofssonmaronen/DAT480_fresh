import cocotb
from cocotb.clock import Clock
from cocotb.triggers import RisingEdge
from cocotb.types import LogicArray, Range

async def check_match(dut, pattern_index, wait_count):
    for _ in range(wait_count):
        await RisingEdge(dut.ap_clk)
    assert dut.so_tdata.value[pattern_index] == 1, f"Pattern {pattern_index} did not match"
    #print(f"Pattern {pattern_index} matched!")

@cocotb.test()
async def feed_patterns(dut):

    clock = Clock(dut.ap_clk, 10, "ns")
    clock.start()

    dut.ap_rst_n.value = 0
    for _ in range(3):
        await RisingEdge(dut.ap_clk)
    dut.ap_rst_n.value = 1

    dut.so_tready.value = 1
    dut.si_tvalid.value = 1
    dut.si_tkeep.value = 0xFFFFFFFFFFFFFFFF

    patterns = []
    with open("../inputs/patterns_bits.txt") as f:
        #patterns.append("00001000")
        for line in f:
            bits = line.strip()
            patterns.append(bits)

    data_width = 512
    throughput = 8

    index = 0
    for bits in patterns:
        assert len(bits) % throughput == 0, f"Pattern length {len(bits)} is not divisible by 8"
        wait_count = int(len(bits)/throughput)
        cocotb.start_soon(check_match(dut, index, wait_count+3))
        for i in range(0, len(bits), 8):
            byte = LogicArray('0'*(data_width-throughput)+bits[i:i+throughput],data_width)
            dut.si_tdata.value = byte
            await RisingEdge(dut.ap_clk)
        index = index + 1
