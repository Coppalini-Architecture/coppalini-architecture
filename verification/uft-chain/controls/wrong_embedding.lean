import proofs.UFTChain.Manifest
example : UFTChain.XiEmbedding.embedding.transpose * UFTChain.XiEmbedding.tensor * UFTChain.XiEmbedding.embedding = 2 • UFTChain.XiEmbedding.rootMetric := by rw [UFTChain.XiEmbedding.embedding_gram]; norm_num [UFTChain.XiEmbedding.rootMetric]
