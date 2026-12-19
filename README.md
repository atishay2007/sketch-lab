# sketch-lab

Pure-Python implementations of probabilistic data structures and streaming algorithms, each paired with a `unittest` suite.

## Included Structures
- `bloom_filter.py`: Bloom filter using double hashing
- `counting_bloom.py`: Counting Bloom filter with deletion support
- `cuckoo_filter.py`: Cuckoo filter with fingerprint kicks and deletes
- `count_min.py`: Count-Min Sketch for approximate frequency counts
- `count_sketch.py`: Count Sketch for unbiased frequency estimates
- `heavy_hitters.py`: Misra-Gries frequent-items summary
- `hyperloglog.py`: HyperLogLog distinct count estimator
- `minhash.py`: MinHash Jaccard similarity estimator
- `reservoir.py`: Algorithm R reservoir sampling
- `skip_list.py`: randomized multi-level Skip List with range queries

## Run Tests
```bash
python3 -m unittest discover -v
```
