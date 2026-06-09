class Contact:
    """Contact class with name and phone"""
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone
        self.prev = None
        self.next = None

class Node:
    """Node for doubly linked list"""
    def __init__(self, contact):
        self.contact = contact
        self.prev = None
        self.next = None

class DoublyLinkedList:
    """Doubly linked list to store contacts in order"""
    def __init__(self):
        self.head = None
        self.tail = None
    
    def append(self, contact_node):
        """Add a node to the end of the list"""
        if not self.head:
            self.head = contact_node
            self.tail = contact_node
        else:
            self.tail.next = contact_node
            contact_node.prev = self.tail
            self.tail = contact_node
    
    def remove(self, contact_node):
        """Remove a node from the list"""
        # If node is head
        if contact_node == self.head:
            self.head = contact_node.next
            if self.head:
                self.head.prev = None
        
        # If node is tail
        if contact_node == self.tail:
            self.tail = contact_node.prev
            if self.tail:
                self.tail.next = None
        
        # Adjust neighbors
        if contact_node.prev:
            contact_node.prev.next = contact_node.next
        if contact_node.next:
            contact_node.next.prev = contact_node.prev
    
    def display_forward(self):
        """Display all contacts from head to tail"""
        if not self.head:
            print("\nNo contacts in the list.")
            return
        
        print("\n" + "="*50)
        print("CONTACTS (Forward Order):")
        print("="*50)
        current = self.head
        index = 1
        while current:
            print(f"{index}. {current.contact.name}: {current.contact.phone}")
            current = current.next
            index += 1
        print("="*50)
    
    def display_backward(self):
        """Display all contacts from tail to head"""
        if not self.tail:
            print("\nNo contacts in the list.")
            return
        
        print("\n" + "="*50)
        print("CONTACTS (Backward Order):")
        print("="*50)
        current = self.tail
        index = 1
        while current:
            print(f"{index}. {current.contact.name}: {current.contact.phone}")
            current = current.prev
            index += 1
        print("="*50)

class ContactManager:
    """Main contact management system"""
    def __init__(self):
        # Hash table (Python dict) for quick lookup by name
        self.hash_table = {}
        # Doubly linked list for ordered storage
        self.linked_list = DoublyLinkedList()
    
    def naive_substring_search(self, text, pattern):
        """
        Naive string matching algorithm
        Returns True if pattern exists in text, False otherwise
        """
        if not pattern:
            return True
        
        n = len(text)
        m = len(pattern)
        
        # Slide pattern over text
        for i in range(n - m + 1):
            # Check if pattern matches at position i
            match = True
            for j in range(m):
                if text[i + j].lower() != pattern[j].lower():
                    match = False
                    break
            if match:
                return True
        return False
    
    def add_contact(self, name, phone):
        """Add a new contact"""
        # Check if contact already exists
        if name in self.hash_table:
            print(f"\nError: Contact '{name}' already exists!")
            return False
        
        # Create new contact object
        contact = Contact(name, phone)
        
        # Create node for linked list
        node = Node(contact)
        
        # Store in hash table (dictionary) with same object reference
        self.hash_table[name] = node
        
        # Add to linked list
        self.linked_list.append(node)
        
        print(f"\nContact '{name}' added successfully!")
        return True
    
    def search_by_keyword(self, keyword):
        """
        Search contacts using naive substring matching
        """
        if not keyword:
            print("\nPlease provide a search keyword!")
            return []
        
        results = []
        current = self.linked_list.head
        
        # Traverse linked list and check each name
        while current:
            if self.naive_substring_search(current.contact.name, keyword):
                results.append(current.contact)
            current = current.next
        
        # Display results
        if results:
            print(f"\n{'='*50}")
            print(f"SEARCH RESULTS FOR KEYWORD: '{keyword}'")
            print(f"{'='*50}")
            for i, contact in enumerate(results, 1):
                print(f"{i}. {contact.name}: {contact.phone}")
            print(f"{'='*50}")
        else:
            print(f"\nNo contacts found containing '{keyword}'")
        
        return results
    
    def search_by_exact_name(self, name):
        """
        Quick lookup using hash table (dictionary)
        """
        if name in self.hash_table:
            node = self.hash_table[name]
            print(f"\n{'='*50}")
            print(f"CONTACT FOUND:")
            print(f"{'='*50}")
            print(f"Name: {node.contact.name}")
            print(f"Phone: {node.contact.phone}")
            print(f"{'='*50}")
            return node.contact
        else:
            print(f"\nContact '{name}' not found!")
            return None
    
    def delete_contact(self, name):
        """Delete a contact by name"""
        if name not in self.hash_table:
            print(f"\nError: Contact '{name}' not found!")
            return False
        
        # Get node from hash table
        node = self.hash_table[name]
        
        # Remove from linked list
        self.linked_list.remove(node)
        
        # Remove from hash table
        del self.hash_table[name]
        
        print(f"\nContact '{name}' deleted successfully!")
        return True
    
    def display_all_forward(self):
        """Display all contacts in forward order"""
        self.linked_list.display_forward()
    
    def display_all_backward(self):
        """Display all contacts in backward order"""
        self.linked_list.display_backward()
    
    def get_contact_count(self):
        """Get total number of contacts"""
        return len(self.hash_table)

def main():
    """Main program with text menu"""
    manager = ContactManager()
    
    # Add some sample contacts for demonstration
    sample_contacts = [
        ("Edem Ukoh", "08147408802"),
        ("Okon Essang", "0705766694"),
        ("Effiong Bob", "09065757759"),
        ("Enang Okon", "08146584903"),
        ("Ngozi Uzor", "06123967845"),
        ("Sarah Effiong", "08239785480"),
        ("Ezra Mabel", "08134444897"),
    ]
    
    for name, phone in sample_contacts:
        manager.add_contact(name, phone)
    
    print("\n" + "="*50)
    print("WELCOME TO CONTACT MANAGEMENT SYSTEM")
    print("="*50)
    print(f"Loaded {len(sample_contacts)} sample contacts.")
    
    while True:
        # Display menu
        print("\n" + "="*50)
        print("MAIN MENU")
        print("="*50)
        print("1. Add Contact")
        print("2. Search by Keyword (Substring Match)")
        print("3. Search by Exact Name (Hash Table)")
        print("4. View All Contacts (Forward)")
        print("5. View All Contacts (Backward)")
        print("6. Delete Contact")
        print("7. Exit")
        print("="*50)
        
        choice = input("Enter your choice (1-7): ").strip()
        
        if choice == '1':
            print("\n--- ADD NEW CONTACT ---")
            name = input("Enter contact name: ").strip()
            phone = input("Enter phone number: ").strip()
            
            if name and phone:
                manager.add_contact(name, phone)
            else:
                print("\nError: Name and phone number are required!")
        
        elif choice == '2':
            print("\n--- SEARCH BY KEYWORD ---")
            keyword = input("Enter keyword to search: ").strip()
            manager.search_by_keyword(keyword)
        
        elif choice == '3':
            print("\n--- SEARCH BY EXACT NAME ---")
            name = input("Enter exact name: ").strip()
            manager.search_by_exact_name(name)
        
        elif choice == '4':
            manager.display_all_forward()
        
        elif choice == '5':
            manager.display_all_backward()
        
        elif choice == '6':
            print("\n--- DELETE CONTACT ---")
            name = input("Enter name to delete: ").strip()
            manager.delete_contact(name)
        
        elif choice == '7':
            print("\n" + "="*50)
            print("Thank you for using Contact Management System!")
            print("Goodbye!")
            print("="*50)
            break
        
        else:
            print("\nInvalid choice! Please enter a number between 1 and 7.")

if __name__ == "__main__":
    main()