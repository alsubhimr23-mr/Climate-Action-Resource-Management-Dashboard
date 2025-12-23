"""
Name:Manar AL Subhi
ID  :137614
Section: 01


#resources list:
A resource record: (ID, name, category, units_available): 
    1.ID – unique integer
    2.name – name of the resource (e.g., Soil Carbon Test Kit) 
    3.category – type of climate action activity (e.g., air monitoring, forestry, water analysis )
    4.units_available – number of available units 
    
#volunteers list:
volunteer’s record: {ID,name,assigned_resources}    
    1.ID – unique volunteer ID 
    2.name – volunteer’s name 
    3.assigned_resources – list of resource IDs assigned to the volunteer. 

#assignment_logs list:
resource assignment: (volunteer_ID, resource_ID)


"""
# Sample resources (5 per category, 3 categories = 15 resources)
resources = [
    # Air Monitoring (5 resources)
    (101, "Portable Air Quality Sensor", "Air Monitoring", 5),
    (107, "CO2 Emission Tracker", "Air Monitoring", 8),
    (108, "Particulate Matter Monitor", "Air Monitoring", 3),
    (109, "Ozone Level Detector", "Air Monitoring", 6),
    (110, "Indoor Air Quality Tester", "Air Monitoring", 4),
    
    # Water Monitoring (5 resources)
    (102, "Soil Carbon Test Kit", "Water Monitoring", 3),
    (103, "Water pH and Contaminant Meter", "Water Monitoring", 7),
    (111, "Water Turbidity Meter", "Water Monitoring", 2),
    (112, "Dissolved Oxygen Meter", "Water Monitoring", 5),
    (113, "Water Sampling Kit", "Water Monitoring", 9),
    
    # Forestry (5 resources)
    (104, "Tree Planting Tool Set", "Forestry", 2),
    (114, "Sapling Nursery Kit", "Forestry", 4),
    (115, "Forest Canopy Analyzer", "Forestry", 1),
    (116, "Soil Moisture Sensor", "Forestry", 6),
    (117, "Biodiversity Assessment Kit", "Forestry", 3),
    
    # Additional categories for demonstration
    (105, "Solar Energy Demonstration Kit", "Renewable Energy", 4),
    (106, "Coastal Erosion Measurement Device", "Climate Impact Assessment", 6)
]

#Initilize volunteers list {ID,name,assigned_resources}:
volunteers = [ 
    {"ID": 1, "name": "Aisha Al-Harthy", "assigned_resources": [101, 102, 103, 104]}, 
    {"ID": 2, "name": "Mohammed Al-Balushi", "assigned_resources": []}, 
    {"ID": 3, "name": "Sara Al-Mahrouqi", "assigned_resources": [102]}, 
    {"ID": 4, "name": "Omar Al-Hinai", "assigned_resources": [103, 106]}, 
    {"ID": 5, "name": "Laila Al-Zadjali", "assigned_resources": []}] 

#Initilize assignment_logs list (volunteer_ID, resource_ID):
assignment_logs = [ (1, 101), (1, 104), (3, 102), (4, 103), (4, 106)] 

"""
1) A Function to Add a new climate-action resource with details: ID, name, category, and units_available. 
Reads resource details from user input and show invalid input messege if user enter invalid value. 
"""
def Add_new_resource():
    print("\n-------------------- Add new resource --------------------\n")
    try:
        ID_resource = int(input("Enter the Resource ID:"))
        for resource in resources:
            if resource[0] == ID_resource:
                print("The Resource ID %d already exists!!" % ID_resource)
                return
       
        resource_name     = input("Enter the Resource name:")
        resource_category = input("Enter the Resource category (Air Monitoring/Soil Analysis/Water Monitoring/Forestry/Renewable Energy/Climate Impact Assessment):")
        resource_units    = int(input("Enter the Resource units available:"))  
        
        new_Resource = (ID_resource,resource_name,resource_category,resource_units)
        resources.append(new_Resource)
        print(f"\nSuccessfully added resource: {resource_name}")
        
    except ValueError:
        print("Error: Please enter valid numeric values !!")
    except Exception as e:
        print(f"Error: {e}")
        

#=====================================================================================
"""
2) A Function to Assign a resource to a volunteer by reading the resource from the standard 
input and implementing a greedy decision, assigning the resource to the volunteer with least resources and then Update the data structures accordingly
"""
def Assign_resource():
    print("\n-------------------- Assign resource to a volunteer  --------------------\n")
    
    if not resources:
        print("There is no resources available!!")
        return
    
    if not volunteers:
        print("There is no volunteers available!!")
        return
    
    try:
        print("All Available Resources:")
        print("Resource ID     Resource name                       Resource category           Resource available units")
        print("-"*100)
        for resource in resources:
            if resource[3] > 0:
                print("%-15d %-35s %-30s %d" %(resource[0],resource[1],resource[2],resource[3]))
                
        ID_resource = int(input("Enter Resource ID to assign:"))   
        
             
        #Initilize statue that no found resource
        Found = None
        Index  = -1
            
        for i,resource in enumerate(resources):
            if resource[0] == ID_resource:
               Found = resource
               Index  = i
               break
       
        if not Found :
            print(f"Resource ID: {ID_resource} not found!!")
            return
        
        if resource[3] <= 0:
            print(f"Resource {Found[1]} with ID {ID_resource} is out of stock!!")
            return
            
        #Greedy algorithim:
        min_assignments    = float('inf')
        volunteer_selected = None
        
        
        for i,volunteer in enumerate(volunteers):
            current_assign = len(volunteer["assigned_resources"])
            if current_assign < min_assignments:
                min_assignments    = current_assign
                volunteer_selected = volunteer
                
                
        volunteer_selected["assigned_resources"].append(ID_resource)
        Update_resource   = (Found[0],Found[1],Found[2],Found[3]-1)
        resources[Index] = Update_resource
        assignment_logs.append((volunteer_selected["ID"],ID_resource))
        print(f"\nResource '{Found[1]}' assigned to {volunteer_selected['name']}")
        print(f"Assignment logged: Volunteer ID {volunteer_selected['ID']}, Resource ID {ID_resource}")
    
    except ValueError:
        print("Error: Please enter a valid numeric Resource ID!")

    except Exception as e:
        print(f"Error: {e}")
#===========================================
"""
3) A Function to list all the resources provided to a certain volunteer provided as input parameter read from the standard input.
Also write a recursive function which calculates the overall number of resources available in the 
inventory.  The results should be printed to the standard output. 
"""
def List_ALL_volunteer_resoueces():
    print("\n-------------------- List resources  --------------------\n")
    
    if not volunteers:
        print("There is no volunteers registered!!")
        return
    
    try:
        print("All Registered Volunteers:")
        print("Volunteer ID     Volunteer name")
        print("-"*40)
        for volunteer in volunteers:
            print("%-15d %-35s" %(volunteer['ID'],volunteer['name']))
                
        volunteer_ID = int(input("Enter volunteer ID:"))   
        
        #Find Volunteer:
        Found = None
        for volunteer in volunteers:
            if volunteer["ID"] == volunteer_ID:
                Found = volunteer
                break 
            
        if not Found:
            print(f"Volunteer ID: {volunteer_ID} not found!!")
            return    
        
        print(f"\nResources assigned to {Found['name']}:")
        if not Found["assigned_resources"]:
            print("No resources assigned!!")
        else:
            print("Resource ID     Resource name                       Resource category           Resource available units")
            print("-"*100)
            for resource_id  in Found["assigned_resources"]:
                for resource in resources:
                    if resource[0] == resource_id:
                        print("%-15d %-35s %-30s %d" %(resource[0],resource[1],resource[2],resource[3]))
                        break
   
    except ValueError:
        print("Error: Please enter a valid numeric Volunteer ID!")

    except Exception as e:
        print(f"Error: {e}")
#=========================================================        
"""
4) A function that recursively calculates the overall number of resources available in the inventory
"""       
def Recursive_Count_Resources(resources_lst,index=0):
    
    # Base case: empty list
    if len(resources_lst) == index:
        return 0
            
    else:
        return resources_lst[index][3] + Recursive_Count_Resources(resources_lst,index+1)

    
def List_total_resources():
    print("\n-------------------- List total number of resources --------------------\n")
    Total = Recursive_Count_Resources(resources,index=0)
    print("Total resource units available: ",Total)
    
    # Also show units by category
    print("\nUnits in each category:")
    categories = {}
    for resource in resources:
        category = resource[2]
        categories[category] = categories.get(category, 0) + resource[3]
    
    for category, count in categories.items():
        print(f"  {category}: {count} units")
  
#============================================  
  
"""
5) A Function to Organize resources by category that implementing merge sort to sort the 
resources for every specific category
"""  

def Merge_Sort_Resource(Resource_lst):
    if len(Resource_lst) <= 1:
        return Resource_lst
    
    mid = len(Resource_lst)//2
    left_Half  = Merge_Sort_Resource(Resource_lst[:mid])
    right_Half = Merge_Sort_Resource(Resource_lst[mid:])
    
    return Merge_List(left_Half,right_Half)
    
def Merge_List(left,right):
    result = []
    i=j=0
    
    while i< len(left) and j < len(right):
        # Sort by resource name (index 1 in tuple)
        if left[i][1] < right[j][1]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
            
    result.extend(left[i:])
    result.extend(right[j:])  
    
    return result

def Organize_by_Category():
    print("\n-------------------- Organize resources by category  --------------------\n")
    
    if not resources:
        print("There is No resources available!!")
        return
    
    # Group resources by category
    resources_by_category = {}
    for resource in resources:
        category = resource[2]
        if category not in resources_by_category:
            resources_by_category[category] = []
        resources_by_category[category].append(resource)
    
    # Sort resources within each category using merge sort
    for category in resources_by_category:
        resources_by_category[category] = Merge_Sort_Resource(resources_by_category[category])
    
    # Display sorted resources by category
    for category, category_resources in resources_by_category.items():
        print(f"\n{category}:")
        print("Resource ID     Resource name                   Resource available units")
        print("-"*70)
        for resource in category_resources:
            print("%-15d %-35s  %d" %(resource[0],resource[1],resource[3]))
#============================================================         

"""
6) A Function to finds those resources which are low in stock. 
All the resources which fall bellow a certain threshold 
"""
def List_low_stock():
    print("\n-------------------- List low-stock resources ---------------------\n")
    
    if not resources:
        print("There is no resources available!!")
        return
    
    try:
        Threshold = int(input("Enter Low-stock threshold (minimum units):"))
        Low_Stock_Resource = []
        for resource in resources:
            if resource[3] < Threshold:
                Low_Stock_Resource.append(resource)
                
        if not Low_Stock_Resource:
            print(f"No resources below threshold of {Threshold} units")
        else:    
            print(f"\nResources with stock below {Threshold} units:\n")
            print("\nResource ID     Resource name                       Resource category           Resource available units")
            print("-"*100)
            for resource in Low_Stock_Resource:
                print("%-15d %-35s %-30s %d" %(resource[0],resource[1],resource[2],resource[3]))
                  
            sorted_by_stock = sorted(Low_Stock_Resource, key=lambda x: x[3]) 
            print("\nMost critical (sorted by stock level):")
            for resource in sorted_by_stock:
                print(f"  {resource[1]} - Only {resource[3]} units left")


    except ValueError:
        print("Error: Please enter a valid numeric threshold!")
    except Exception as e:
        print(f"Error: {e}")    



#===================================================
"""
 A Function to show all possible choice of the menu to be implemented
"""
def Display_Menu():
    print("\n" + "="*100)
    print("                 Climate Action Resource Management Dashboard      ")
    print( "="*100 )
    print("\nPlease select an option from the menu below:")  
    print("""
1) Add new resource 
2) Assign resource to a volunteer 
3) List resources 
4) List total number of resources 
5) Organize resources by category 
6) List low-stock resources 
7) Exit
          """)
 
#======================================================
"""
 The main Function to show the begining of dashboard and call all functions
"""          
def main():
    print("\nWelcome to Climate Action Resource Management Dashboard!")

    while True:
        Display_Menu()
        
        try:
            choice = input("\nEnter your choice (1-7): ").strip()
            
            if   choice == '1': Add_new_resource()
            elif choice == '2': Assign_resource()
            elif choice == '3': List_ALL_volunteer_resoueces()                
            elif choice == '4': List_total_resources()
            elif choice == '5': Organize_by_Category()
            elif choice == '6': List_low_stock()               
            elif choice == '7':                
                print("\nThank you for using the Climate Action Resource Management Dashboard!")
                print("Exiting program...")
                break
            else:
                print("Invalid choice! Please enter a number between 1 and 8.")
        
        except KeyboardInterrupt:
            print("\n\nProgram interrupted by user. Exiting...")
            break
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

main()
