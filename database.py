from sys import argv

def all_functions():
    dictionary={}

    def create(list):
        table_name=list[1]
        columns=list[2].split(",")
        cleaned_columns= [col.strip() for col in columns]
        dictionary[table_name]={"columns": cleaned_columns, "rows": []}      #{table_name:{"columns":[column1,column2...],"rows": []
        print("###################### CREATE #########################")
        print(f"Table '{table_name}' created with columns: {cleaned_columns}")
        print("#######################################################\n")

    def insert(list):
        table_name=list[1]
        data = list[2].split(",")
        cleaned_data = [col.strip() for col in data]
        try:
            record=dict(zip(dictionary[table_name]["columns"], cleaned_data))
            dictionary[table_name]["rows"].append(record)     # "rows": [{column1: row1.....},{column1: row_1...}]
            columns=dictionary[table_name]["columns"]
            columns_widths=[]
            for col in columns:
                columns_widths.append(max(len(str(row[col])) for row in dictionary[table_name]["rows"]))    #finding the longest row
            i=0
            for col in columns:
                columns_widths[i]=max(columns_widths[i],len(str(col)))    #comparing the longest row with the column's length
                i+=1

            horizontal_line="+"
            for width in columns_widths:
                horizontal_line+="-"*(width+2)+"+"     #making the basic line

            header_row="| "
            for i,col in enumerate(columns):
                header_row+=col.ljust(columns_widths[i])+" | "      # making the row with the column names

            data_row = ""
            for row in dictionary[table_name]["rows"]:
                num = 0
                data_row += "| "
                while num < len(columns):
                    for col in columns:
                        data_row += row[col].ljust(columns_widths[num]) + " | "
                        num += 1
                data_row = data_row + "\n"
            data_row=data_row.rstrip("\n")  #removing the new line at the end

            print("###################### INSERT #########################")
            print(f"Inserted into ’{table_name}’: {tuple(cleaned_data)}\n")    #transforming the list to a tuple   ('data1','data2'...)
            print(f"Table: {table_name}")
            print(horizontal_line)
            print(header_row)
            print(horizontal_line)
            print(data_row)
            print(horizontal_line)
            print("#######################################################\n")
        except:
            print("###################### INSERT #########################")      #if the table name doesn't exist
            print(f"Table {table_name} not found")
            print(f"Inserted into '{table_name}': {tuple(cleaned_data)}")
            print("#######################################################\n")

    def select(list):
        table_name=list[1]
        try:
            if table_name not in dictionary:
                conditions = list[2].split("WHERE")[1]
                conditions = eval(conditions)
                raise KeyError(f"Table {table_name} not found")    #if table name doesn't exist

            columns, conditions = list[2].split("WHERE")
            conditions = eval(conditions)
            columns = [columns.strip()]

            result = []
            if columns==['*']:        #îf there is no specified column then select all the columns
                columns= dictionary[table_name]["columns"]

            else:
                columns=columns[0].split(",")
                for col in columns:
                    if col not in dictionary[table_name]["columns"]:    #if column name doesn't exist
                        raise KeyError(f"Column {col} does not exist")

            for key in conditions.keys():       #if the given condition doesn't exist
                if key not in dictionary[table_name]["columns"]:
                    raise KeyError(f"Column {key} does not exist")


            for row in dictionary[table_name]["rows"]:
                if all(row[key] == value for key, value in conditions.items()):   #checking all the conditions to select
                    result.append([row[col] for col in columns])

            i=0
            for item in result:
                new_item=tuple(item)
                result[i]=new_item
                i+=1
            print("###################### SELECT #########################")
            print(f"Condition: {conditions}")
            print(f"Select result from '{table_name}': {result}")
            print("#######################################################\n")
        except KeyError as e:
            print("###################### SELECT #########################")
            message=str(e).replace("'","")    #to write without '
            print(message)
            print(f"Condition: {conditions}")
            print(f"Select result from '{table_name}': None")
            print("#######################################################\n")

    def update(list):
        class TableNameError(Exception):     #making an exception for the wrong table name
            pass
        table_name=list[1]
        try:
            if table_name not in dictionary:
                updates,conditions = list[2].split("WHERE")
                updates = eval(updates)
                conditions = eval(conditions)
                raise TableNameError(f"Table {table_name} not found")

            updates,conditions=list[2].split("WHERE")
            updates=eval(updates)   #transforming string to dictionary
            conditions=eval(conditions)
            columns = dictionary[table_name]["columns"]
            for col in updates:
                if col not in dictionary[table_name]["columns"]:
                    raise KeyError(f"Column {col} does not exist")

            for key in conditions.keys():
                if key not in dictionary[table_name]["columns"]:
                    raise KeyError(f"Column {key} does not exist")

            count_of_updates=0
            for row in dictionary[table_name]["rows"]:
                if all(row[key] == value for key, value in conditions.items()):    #checking all the conditions to update
                    for key1,value1 in updates.items():
                        row[key1]=value1   #changing the row with the new key and value
                        count_of_updates+=1

            columns_widths = []
            for col in columns:
                columns_widths.append(max(len(str(row[col])) for row in dictionary[table_name]["rows"]))  #finding the longest column
            i = 0
            for col in columns:
                 columns_widths[i] = max(columns_widths[i], len(str(col)))
                 i += 1

            horizontal_line = "+"
            for width in columns_widths:
                horizontal_line += "-" * (width + 2) + "+"

            header_row = "| "
            for i, col in enumerate(columns):
                header_row += col.ljust(columns_widths[i]) + " | "   # 'ljust' will left align the string

            data_row = ""
            for row in dictionary[table_name]["rows"]:
                num = 0
                data_row += "| "
                while num < len(columns):
                    for col in columns:
                        data_row += row[col].ljust(columns_widths[num]) + " | "
                        num += 1
                data_row = data_row + "\n"
            data_row = data_row.rstrip("\n") #removing the new line at the end

            print("###################### UPDATE #########################")
            print(f"Updated ’{table_name}’ with {updates} where {conditions}")
            print(f"{count_of_updates} rows updated.\n")
            print(f"Table: {table_name}")
            print(horizontal_line)
            print(header_row)
            print(horizontal_line)
            print(data_row)
            print(horizontal_line)
            print("#######################################################\n")
        except TableNameError as e:
            print("###################### UPDATE #########################")
            print(f"Updated ’{table_name}’ with {updates} where {conditions}")
            message=str(e).replace("'","")
            print(message)
            print("0 rows updated.")
            print("#######################################################\n")
        except KeyError as e:
            print("###################### UPDATE #########################")
            print(f"Updated ’{table_name}’ with {updates} where {conditions}")
            message = str(e).replace("'", "")
            print(message)
            print("0 rows updated.\n")
            print(f"Table: {table_name}")
            columns_widths = []
            for col in columns:
                columns_widths.append(max(len(str(row[col])) for row in dictionary[table_name]["rows"]))
            i = 0
            for col in columns:
                columns_widths[i] = max(columns_widths[i], len(str(col)))
                i += 1

            horizontal_line = "+"
            for width in columns_widths:
                horizontal_line += "-" * (width + 2) + "+"

            header_row = "| "
            for i, col in enumerate(columns):
                header_row += col.ljust(columns_widths[i]) + " | "

            data_row = ""
            for row in dictionary[table_name]["rows"]:
                num = 0
                data_row += "| "
                while num < len(columns):
                    for col in columns:
                        data_row += row[col].ljust(columns_widths[num]) + " | "
                        num += 1
                data_row = data_row + "\n"
            data_row = data_row.rstrip("\n")
            print(horizontal_line)   #making and printing the old table
            print(header_row)
            print(horizontal_line)
            print(data_row)
            print(horizontal_line)
            print("#######################################################\n")

    def delete(list):
        table_name=list[1]
        conditions=list[2].split("WHERE")
        conditions=conditions[1]
        conditions=eval(conditions)
        if table_name not in dictionary:
            print("###################### DELETE #########################")
            print(f"Deleted from '{table_name}' where {conditions}")
            print(f"Table {table_name} not found")
            print("0 rows deleted.")
            print("#######################################################\n")
            return

        if len(list)==2:  #means there is no specified column
            table_name=table_name.strip()
            count_of_deletes=0
            for row in dictionary[table_name]["rows"][:]:  #deleting all the columns
                dictionary[table_name]["rows"].remove(row)
                count_of_deletes += 1
            print("###################### DELETE #########################")
            print(f"Deleted from '{table_name}'")
            print(f"{count_of_deletes} rows deleted.")
            print("#######################################################\n")

        else:
            try:

                for key in conditions.keys():
                    if key not in dictionary[table_name]["columns"]:
                        raise KeyError(f"Column {key} does not exist")
                for key,value in conditions.items():
                    if type(value) is not str:
                        conditions[key]=str(value)  # if value is not string then make it string

                count_of_deletes=0
                list_of_rows=dictionary[table_name]["rows"]
                for row in list_of_rows:
                    if all(row[key] == value for key, value in conditions.items()):
                        list_of_rows.remove(row)
                        count_of_deletes+=1
                new_conditions=list[2].split("WHERE")
                new_conditions=eval(new_conditions[1])  # it's for writing without changing the original type of values


                columns = dictionary[table_name]["columns"]
                columns_widths = []
                for col in columns:
                    columns_widths.append(max(len(str(row[col])) for row in dictionary[table_name]["rows"]))
                i = 0
                for col in columns:
                    columns_widths[i] = max(columns_widths[i], len(str(col)))
                    i += 1

                horizontal_line = "+"
                for width in columns_widths:
                    horizontal_line += "-" * (width + 2) + "+"

                header_row = "| "
                for i, col in enumerate(columns):
                    header_row += col.ljust(columns_widths[i]) + " | "

                data_row = ""
                for row in dictionary[table_name]["rows"]:
                    num = 0
                    data_row += "| "
                    while num < len(columns):
                        for col in columns:
                            data_row += row[col].ljust(columns_widths[num]) + " | "
                            num += 1
                    data_row = data_row + "\n"
                data_row = data_row.rstrip("\n")

                print("###################### DELETE #########################")
                print(f"Deleted from ’{table_name}’ where {new_conditions}")
                print(f"{count_of_deletes} rows deleted.\n")
                print(f"Table: {table_name}")
                print(horizontal_line)
                print(header_row)
                print(horizontal_line)
                print(data_row)
                print(horizontal_line)
                print("#######################################################\n")
            except KeyError as e:
                print("###################### DELETE #########################")
                print(f"Deleted from ’{table_name}’ where {conditions}")
                message = str(e).replace("'", "")
                print(message)
                print("0 rows deleted.\n")
                print(f"Table: {table_name}")
                columns = dictionary[table_name]["columns"]
                columns_widths = []
                for col in columns:
                    columns_widths.append(max(len(str(row[col])) for row in dictionary[table_name]["rows"]))
                i = 0
                for col in columns:
                    columns_widths[i] = max(columns_widths[i], len(str(col)))
                    i += 1

                horizontal_line = "+"
                for width in columns_widths:
                    horizontal_line += "-" * (width + 2) + "+"

                header_row = "| "
                for i, col in enumerate(columns):
                    header_row += col.ljust(columns_widths[i]) + " | "

                data_row = ""
                for row in dictionary[table_name]["rows"]:
                    num = 0
                    data_row += "| "
                    while num < len(columns):
                        for col in columns:
                            data_row += row[col].ljust(columns_widths[num]) + " | "
                            num += 1
                    data_row = data_row + "\n"
                data_row = data_row.rstrip("\n")
                print(horizontal_line)   #making the table again but without changing it
                print(header_row)
                print(horizontal_line)
                print(data_row)
                print(horizontal_line)
                print("#######################################################\n")

    def count(list):
        table_name=list[1]
        try:
            if table_name not in dictionary:
                raise KeyError(f"Table {table_name} not found")
            if len(list)==2:  #means there is no specified condition
                count_of_entries=len(dictionary[table_name]["rows"])  #counting all rows
            else:
                conditions=list[2].split("WHERE")
                conditions=eval(conditions[1]) #transforming from string to dictionary
                for key in conditions.keys():
                    if key not in dictionary[table_name]["columns"]:
                        raise KeyError(f"Column {key} does not exist")
                count_of_entries=0
                for row in dictionary[table_name]["rows"]:
                    if all(row[key] == value for key, value in conditions.items()):  #checking all the conditions
                        count_of_entries+=1
            print("###################### COUNT #########################")
            print(f"Count: {count_of_entries}")
            print(f"Total number of entries in ’{table_name}’ is {count_of_entries}")
            print("#######################################################\n")
        except KeyError as e:
            print("###################### COUNT #########################")
            message = str(e).replace("'", "")
            print(message)
            print(f"Total number of entries in ’{table_name}’ is 0")
            print("#######################################################\n")


    def join(list):
        table_names=list[1].split(",")
        table_name1=table_names[0]
        table_name2=table_names[1]
        try:
            for table_name in table_names:
                if table_name not in dictionary:
                    raise KeyError(f"Table {table_name} does not exist")

            column=list[2].split("ON")[1]
            column=column.strip()
            for table_name in table_names:
                if column not in dictionary[table_name]["columns"]:
                    raise KeyError(f"Column {column} does not exist")
            table1=dictionary[table_name1]
            table2=dictionary[table_name2]
            join_data=[]    #[[table1common1,table2common1],[table1common2 table2common2]...]
            for row1 in table1["rows"]:
                for row2 in table2["rows"]:
                    if row1[column]==row2[column]:  #checking if the values are the same
                        join_row=[row1,row2]
                        join_data.append(join_row)
            columns_widths=[]
            first_dic=[]  # joined data from first table
            for item in join_data:
                first_dic.append(item[0])
            second_dic=[]  #joined data from second table
            for item in join_data:
                second_dic.append(item[1])
            columns=table1["columns"]+table2["columns"]  # columns that will be in the header row in the joined table
            for col in table1["columns"]:
                columns_widths.append(max(len(str(row[col])) for row in first_dic))
            for col in table2["columns"]:
                columns_widths.append(max(len(str(row[col])) for row in second_dic))
            i = 0
            for col in columns:
                columns_widths[i] = max(columns_widths[i], len(str(col)))
                i += 1

            horizontal_line = "+"
            for width in columns_widths:
                horizontal_line += "-" * (width + 2) + "+"

            header_row = "| "
            for i, col in enumerate(columns):
                header_row += col.ljust(columns_widths[i]) + " | "

            data_row = ""
            for item in join_data:
                data_row += "| "
                num=0
                while num < len(table1["columns"]):
                    for col in table1["columns"]:
                        data_row += item[0][col].ljust(columns_widths[num]) + " | "
                        num+=1
                    data_row = data_row + "\n"
            data_row = data_row.rstrip("\n")
            data_row2 = ""
            for item in join_data:
                num=len(table1["columns"])
                while num < len(table2["columns"])+len(table1["columns"]):
                    for col in table2["columns"]:
                        data_row2 +=item[1][col].ljust(columns_widths[num]) + " | "
                        num+=1
                    data_row2 = data_row2 + "\n"
            data_row2 = data_row2.rstrip("\n")
            data_row_lines=data_row.split("\n")   #splitting the lines of the part that belongs table1
            data_row2_lines=data_row2.split("\n") #splitting the lines of the part that belongs table2
            final_data_row=[]     # [first line from table1+ first line from table2,...]
            for i,line in enumerate(data_row_lines):
                final_data_row.append(line+data_row2_lines[i])
            table_name1=table_name1.strip("'")
            table_name2=table_name2.strip("'")
            print("####################### JOIN ##########################")
            print(f"Join tables {table_name1} and {table_name2}")
            print(f"Join result ({len(first_dic)} rows):\n")
            print("Table: Joined Table")
            print(horizontal_line)
            print(header_row)
            print(horizontal_line)
            for a in final_data_row:
                print(a)
            print(horizontal_line)
            print("#######################################################\n")
        except KeyError as e:
            print("####################### JOIN ##########################")
            print(f"Joın tables {table_name1} and {table_name2}")
            message = str(e).replace("'", "")
            print(message)
            print("#######################################################\n")

    f_in=open(argv[1],"r")
    for line in f_in:
        if "CREATE_TABLE" in line:
            line=line.replace("CREATE_TABLE","")
            line=line.split(" ",2)
            create(line)
        elif "INSERT" in line:
            line=line.replace("INSERT","")
            line = line.split(" ", 2)
            insert(line)
        elif "SELECT" in line:
            line=line.replace("SELECT","")
            line = line.split(" ", 2)
            select(line)
        elif "UPDATE" in line:
            line=line.replace("UPDATE","")
            line = line.split(" ", 2)
            update(line)
        elif "DELETE" in line:
            line = line.replace("DELETE", "")
            line = line.split(" ", 2)
            delete(line)
        elif "COUNT" in line:
            line = line.replace("COUNT", "")
            line = line.split(" ", 2)
            count(line)
        elif "JOIN" in line:
            line=line.replace("JOIN", "")
            line = line.split(" ", 2)
            join(line)

def main():
    all_functions()
if __name__=="__main__":
    main()
















