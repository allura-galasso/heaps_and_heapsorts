def idx_left(L, idx, right):
    """Return the index of the left child of the entry at index idx."""
    
    left =  (2 * idx) + 1 

    # if the index is None return None
    return left if left < len(L) and left <= right else None

def idx_right(L, idx, right):
    """Return the index of the right child of the entry at index idx."""
    
    rightidx = (2 * idx) + 2

    # if the index is None return None
    return rightidx if rightidx < len(L) and rightidx <= right else None

def idx_max_child(L, idx, right):
    """Return the index of the maximum child of the entry at index idx."""

    # get the index of the left and right child
    ileft = idx_left(L, idx, right) 
    iright = idx_right(L, idx, right)

    # if the index is None return None
    if ileft is None:
        return None
    
    if iright is None:
        return ileft
    
    return ileft if L[ileft] > L[iright] else iright

    
def swap(L, i, j):
    """Swap the elements at index i and j in list L."""

    L[i], L[j] = L[j], L[i]
    
def downheap(L, idx, right):
    """Downheap the element at index idx in list L."""

    # get the index of the maximum child
    imax = idx_max_child(L, idx, right)

    # if the index is None return None
    # if the element at index idx is less than the element at index imax swap them
    if imax is not None and L[idx] < L[imax]:
        swap(L, idx, imax)
        downheap(L, imax, right)

def heapsort(L):
    """Sort the list L using heapsort algorithm."""

    # build the heap
    n = len(L)
    for i in reversed(range(n // 2)):
        downheap(L, i, n - 1)

    # sort the list
    for end in range(n - 1, 0, -1):
        swap(L, 0, end)
        downheap(L, 0, end - 1)
