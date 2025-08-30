from entry import Entry

class Heap:
    def __init__(self):
        """
        Initialize an empty heap.
        """
        self._L = []
        self._idx = {}

    def __len__(self):
        """
        Return the number of entries in the heap.
        """
        # if the heap is empty return 0
        if self._L is None: 
            return 0
        # return the length of the heap
        return len(self._L)

    def __iter__(self):
        """
        Return the minimum entry for the heap till it is empty.
        """
        # while the heap is not empty
        while len(self) > 0: 

        #yield the minimum entry, yielding it so it repeats till empty
            yield self.remove_min() 

    def idx_parent(self, idx):
        """
        Return the index of the parent of the entry at index idx.
        """
        #as long as the index is greater than 0, return the parent index
        return (idx - 1) // 2 if idx > 0 else None 
    
    def idx_left(self, idx):
        """
        Return the index of the left child of the entry at index idx.
        """
        if idx is None:
            return None
        
        idx_left =  (2 * idx) + 1 

        # if the left index is greater than the length of the heap return None
        if idx_left >= len(self._L): 
            return None
        
        #rerturn the left index
        return idx_left 
    
    def idx_right(self, idx):
        """
        Return the index of the right child of the entry at index idx.
        """
        # if the index is None return None
        if idx is None: 
            return None
        
        idx_right = (2 * idx) + 2 

        # if the right index is greater than the length of the heap return None
        if idx_right >= len(self._L):
            return None
        
        return idx_right

    def idx_min_child(self, idx):
        """
        Return the index of the minimum child of the entry at index idx.
        """
        # Get the left and right child indices
        left = self.idx_left(idx) 
        right = self.idx_right(idx)

        # If left is greater than the length of the heap or None, return None
        if left is None:
            return None
        
        #if the right is greater than the length of the heap or None, return left
        if right is None:
            return left
        
        # Compare the priorities of the left and right children
        # and return the index of the child with the smaller priority
        return left if self._L[left].priority < self._L[right].priority else right     
        
    def insert(self, item, priority):
        """
        Insert an item with the given priority into the heap.
        """
        #create a new entry with the item and priority
        # and append it to the heap
        nentry = Entry(item, priority)
        self._L.append(nentry)

        # Add the item to the index dictionary
        # and get the index of the last entry
        idx = len(self) - 1
        self._idx[item] = idx

        # Move the entry up to its correct position in the heap
        self._upheap(idx)

    def remove_min(self):
        """
        Remove and return the item with the minimum priority from the heap.
        """
        # If the heap is empty, return None
        if len(self._L) == 0:
            return None
        
        # If the heap has only one entry, remove it and return
        if len(self._L) == 1:
            entry = self._L.pop()
            del self._idx[entry.item]
            return entry 
        
        # Swap the first entry with the last entry
        # and remove the last entry
        self._swap(0, len(self._L) - 1)
        entry = self._L.pop()

        # Remove the entry from the index dictionary
        del self._idx[entry.item]

        # Move the new root entry down to its correct position in the heap
        self._downheap(0)

        # Return the removed entry
        return entry
    
    def change_priority(self, item, priority):
        """
        Change the priority of an item in the heap.
        If the item is not in the heap, insert it with the new priority.
        """

        # If the heap is empty, insert the item with the new priority
        if item not in self._idx:
            self.insert(item, priority)
            return self._idx[item]
        
        # If the item is in the heap, get its index and change its priority
        
        idx = self._idx.get(item)
        oldp = self._L[idx].priority
        self._L[idx].priority = priority
        
        # If the priority is less than the old priority, move the entry up
        if priority < oldp:
            self._upheap(idx)

        # If the priority is greater than the old priority, move the entry down
        elif priority > oldp:
            self._downheap(idx)
        
        # Return the index of the entry
        return self._idx[item]

    def _swap(self, i, j):
        """
        Swap the entries at indices i and j in the heap.
        """
        # Swap the entries in the heap
        self._L[i], self._L[j] = self._L[j], self._L[i]

        # Update the index dictionary to reflect the new positions of the entries
        self._idx[self._L[i].item] = i
        self._idx[self._L[j].item] = j

    def _upheap(self, idx):
        """
        Move the entry at index idx up to its correct position in the heap.
        """

        # If the index is None or 0, return
        if idx == 0:
            return
        
        # Get the index of the parent
        parent = self.idx_parent(idx)

        # If the parent index is not None and the entry at idx is less than the entry at parent,
        # swap the entries and move up the heap
        if parent is not None and self._L[idx] < self._L[parent]:
            self._swap(idx, parent)
            self._upheap(parent)
        
    def _downheap(self, idx):
        """
        Move the entry at index idx down to its correct position in the heap.
        """        
        L = self._L

        # Get the index of the minimum child
        child = self.idx_min_child(idx)
        
        # If the child index is not None and the entry at idx is greater than the entry at child,
        # swap the entries and move down the heap
        if child is not None and L[idx] > L[child]:
            self._swap(idx, child)
            self._downheap(child)

    @staticmethod
    def heapify(entries):
        """
        Create a heap from a list of entries.
        """
        # Create a new heap
        heap = Heap()
        heap._L = entries

        #for each entry in the heap, set the index of the entry to its index in the list
        # and move the entry down to its correct position in the heap
        for index, entry in enumerate(entries):
            heap._idx[entry.item] = index
        for i in reversed(range(len(heap._L) // 2)):
            heap._downheap(i)

        # Return the heap
        return heap