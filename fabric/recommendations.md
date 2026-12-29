hey fabric devs!, im currently making a small, modular framework to build a shell..
so for now i have some recommendations/requests i can give you guys :3

>> [!NOTE]
>> if there are some suggestions that you have fixed/added or can't fix/add, please ignore that or comment about that pls :)

### **utils:**
- `get_enum_member`:
  - should expect and raise `AttributeError` if no enum constant was found. (makes debug tad bit easier)

### **widgets:**
- `Revealer`:
  - (if can) it'd be nice if there's a signal that emits if the animation is fully complete for both revealing and unrevealing

### **signals:**
- it'd be nice if there's a function like `.connect_once` or something, that if the signal emits and runs the function, it automatically disconnects
  - sub-suggestion: or.. you can make it so that if function returns True, it keeps the connection and whenever the fn returns False, it disconnects.
