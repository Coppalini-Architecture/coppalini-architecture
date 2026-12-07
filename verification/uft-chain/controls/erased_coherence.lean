import proofs.UFTChain.Manifest
example : (UFTChain.Reader.projector 0 (3/5) (2/5)).lrImag = (UFTChain.Reader.projector 0 (3/5) (-2/5)).lrImag := by norm_num [UFTChain.Reader.projector]
