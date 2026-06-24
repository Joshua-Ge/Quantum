namespace Qcode {
    open Microsoft.Quantum.Intrinsic;
    open Microsoft.Quantum.Canon;
    open Microsoft.Quantum.Measurement;
    open Microsoft.Quantum.Diagnostics;

    operation prepSuperPos(qbits : Qubit[]) : Unit {
        for q in qbits {
            H(q);
        }
    }

    // Oracle marking |11⟩
    operation Oracle(qs : Qubit[]) : Unit {
        // Flip phase of |11⟩
        Controlled Z([qs[0]], qs[1]);
    }

    @
}