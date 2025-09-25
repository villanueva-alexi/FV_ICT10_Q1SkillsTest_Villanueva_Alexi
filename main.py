from pyscript import document, display

def create_order(e):
    blts = (document.getElementById("blts").checked) # .checked returns True if the checkbox is checked, otherwise it returns False
    eds = (document.getElementById("eds").checked) # .checked is used for boolean data type and for checkboxes
    gcs = (document.getElementById("gcs").checked)
    hcs = (document.getElementById("hcs").checked)
    vgs = (document.getElementById("vgs").checked)

    name = str(document.getElementById("name").value)
    location = str(document.getElementById("location").value)
    cont_num = str(document.getElementById("cont_num").value)

    name = name.title()
    location = location.title()

    if not name or not location or not cont_num:
        document.getElementById("output1").innerHTML = f"<br><br>Please fill in all the fields." # using f-string to display message as string
        return # this whole code makes it required to fill in all fields

    price = {
        'BLT Sandwich': 220,
        'Egg Drop Sandwich': 299,
        'Grilled Cheese Sandwich': 200,
        'Ham & Cheese Sandwich': 189,
        'Veggie Sandwich': 189
    }
    # dictionary data type to set the prices of each sandwich item

    items_selected = []
    if blts:
        items_selected.append('BLT Sandwich')
    if eds:
        items_selected.append('Egg Drop Sandwich')
    if gcs:
        items_selected.append('Grilled Cheese Sandwich')
    if hcs:
        items_selected.append('Ham & Cheese Sandwich')
    if vgs:
        items_selected.append('Veggie Sandwich')
    # .append adds items to the list when u check the corresponding checkbox in the html file
    # ex: if blts is checked, 'BLT Sandwich' will be added to the items_selected list and its value will be used to calculate the total price of the checked items

    order_total = sum(price[item] for item in items_selected if item in price)
    # sum() adds up the total price of the selected items 
    # if item in price --> checks if the item is in the price dictionary
    # price[item] --> gets the value of the item from the price dictionary only if it exists in the dictionary + it is selected or checked

    if order_total == 0:
        document.getElementById("output1").innerHTML = f"Please select at least one item from the menu." # using f-string to display message as string
        return # this whole code makes it required to select at least one item from the menu
        
    details = f"""🍽️ Customer\'s Order\n
    Order For \t: {name}
    Location \t: {location}
    Contact \t: {cont_num}\n
    Total \t: {order_total:.2f} PHP
    """ # :.2f is used to format the float value to 2 decimal places

    document.getElementById("output1").innerHTML = f"<pre>{details}</pre>"
