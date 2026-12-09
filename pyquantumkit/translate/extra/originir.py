# translate/extra/openqasm2.py
#    Create: 2026/11/25
#    Update: 2026/12/4
#    Author: Peixun Long
#    Computing Center, Institute of High Energy Physics, CAS

from pyquantumkit.translate.common import get_standard_gatename, get_standard_subroutine_name, \
                                                 FrameworkMapError

# Supported quantum subroutines
SUPPORT_SUBROUTINES = {}

EXPORT_CONSTANTS = {
    'comment' : "// OriginIR code exported from PyQuantumKit",
    'prefix' : "",
    'suffix' : "",
    'stdlib_name' : None,
}

def IMPORT(module_name : str) -> str:
    return f""

def DECLARE(cir_name : str, module_name : str,
            mixed : bool, nqbits : int, ncbits : int) -> str:
    ret = f"QINIT {nqbits}"
    if mixed:
        ret += f"\nCREG {ncbits}"
    return ret

def APPLY(cir_name : str, module_name : str,
          op_name : str, qbits : list[int], paras : list,
          is_qsub : bool = False) -> str:
    if is_qsub:
        # Translation for quantum subroutines
        s = get_standard_subroutine_name(op_name).upper()
        if s not in SUPPORT_SUBROUTINES:
            raise FrameworkMapError(f"Unsupported quantum subroutine: {s}")
    else:
        # Translation for quantum gates
        g = get_standard_gatename(op_name).upper()
        execstr = ""

        # Measurement
        if g == 'M':
            execstr = ""
            for i in range(len(qbits)):
                execstr += f"MEASURE q[{qbits[i]}],c[{paras[i]}]\n"
            return execstr

        # Single qubit gate without parameter
        if g in {'I', 'X', 'Y', 'Z', 'S', 'T', 'H'}:
            execstr = f"{g} q[{qbits[0]}]"
            return execstr

        # Sdag and Tdag
        if g in {'SD', 'TD'}:
            execstr = f"DAGGER\n{g[0]} q[{qbits[0]}]\nENDDAGGER"
            return execstr

        # Two qubit gate without parameter
        if g in {'CX', 'CZ', 'SW'}:
            if g == 'CX':
                g = 'CNOT'
            elif g == 'SW':
                g = 'SWAP'
            execstr = f"{g} q[{qbits[0]}],q[{qbits[1]}]"
            return execstr

        # Single qubit rotation gates
        if g in {'RX', 'RY', 'RZ', 'U1'}:
            execstr = f"{g} q[{qbits[0]}],({paras[0]})"
            return execstr

        # Two qubit rotation gates and CU1 gate
        if g in {'RXX', 'RYY', 'RZZ', 'CU1'}:
            if g == 'CU1':
                g = 'CR'
            execstr = f"{g} q[{qbits[0]}],q[{qbits[1]}],({paras[0]})"
            return execstr

        # Controlled single qubit gates
        if g in {'CY', 'CH', 'CS', 'CU1'}:
            execstr = f"CONTROL q[{qbits[0]}]\n{g[1]} q[{qbits[1]}]\nENDCONTROL"
            return execstr

        # Controlled rotation gates
        if g in {'CRX', 'CRY', 'CRZ'}:
            execstr = f"CONTROL q[{qbits[0]}]\n{g[1:3]} q[{qbits[1]}],({paras[0]})\nENDCONTROL"
            return execstr

        if g == 'CCZ':
            execstr = f"CONTROL q[{qbits[0]}],q[{qbits[1]}]\nZ q[{qbits[2]}]\nENDCONTROL"
            return execstr
        if g == 'CSW':
            execstr = f"CONTROL q[{qbits[0]}]\nSWAP q[{qbits[1]}],q[{qbits[2]}]\nENDCONTROL"
            return execstr
        if g == 'CSD':
            execstr = f"CONTROL q[{qbits[0]}]\nDAGGER\n"
            execstr += f"S q[{qbits[1]}]\n"
            execstr += "ENDDAGGER\nENDCONTROL"
            return execstr
        if g == 'CCX':
            execstr = f"TOFFOLI q[{qbits[0]}],q[{qbits[1]}],q[{qbits[2]}]"
            return execstr
        if g == 'SX':
            execstr = f"H q[{qbits[0]}]\nS q[{qbits[0]}]\nH q[{qbits[0]}]"
            return execstr
        if g == 'SXD':
            execstr = f"H q[{qbits[0]}]\nDAGGER\nS q[{qbits[0]}]\nENDDAGGER\nH q[{qbits[0]}]"
            return execstr
        if g == 'ISW':
            execstr = f"ISWAP q[{qbits[0]}],q[{qbits[1]}]"
            return execstr
        if g == 'U3':
            execstr = f"U3 q[{qbits[0]}],({paras[0]},{paras[1]},{paras[2]})"
            return execstr
        