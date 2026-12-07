import proofs.UFTChain.Manifest
example : UFTChain.Record.appendEvent ([] : List (Nat × Nat)) 3 = [] := by decide +kernel
