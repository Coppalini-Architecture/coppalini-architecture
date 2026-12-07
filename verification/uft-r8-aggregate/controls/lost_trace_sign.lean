import proofs.UFTChain.Manifest
example : UFTChain.centeredOf (UFTChain.neg UFTChain.Q) = UFTChain.sub (UFTChain.scale 2 (UFTChain.neg UFTChain.Q)) UFTChain.ident := by decide +kernel
