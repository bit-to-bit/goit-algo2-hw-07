import pytest
from main1 import LRUCache, range_sum_no_cache, update_no_cache, range_sum_with_cache, update_with_cache
from main2 import fibonacci_lru, SplayTree, fibonacci_splay

def test_lru_cache_functionality():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1
    cache.put(3, 3)    # evicts key 2
    assert cache.get(2) == -1
    cache.put(4, 4)    # evicts key 1
    assert cache.get(1) == -1
    assert cache.get(3) == 3
    assert cache.get(4) == 4

def test_range_sum_and_update():
    array = [1, 2, 3, 4, 5]
    assert range_sum_no_cache(array, 1, 3) == 9
    
    cache = LRUCache(10)
    assert range_sum_with_cache(array, 1, 3, cache) == 9
    
    update_no_cache(array, 2, 10)
    assert range_sum_no_cache(array, 1, 3) == 16
    
    # Must also update cache
    update_with_cache(array, 2, 10, cache)
    assert range_sum_with_cache(array, 1, 3, cache) == 16

def test_fibonacci():
    assert fibonacci_lru(0) == 0
    assert fibonacci_lru(1) == 1
    assert fibonacci_lru(10) == 55
    
    tree = SplayTree()
    assert fibonacci_splay(0, tree) == 0
    assert fibonacci_splay(1, tree) == 1
    assert fibonacci_splay(10, tree) == 55
