def remove_columns_by_columnname(list_of_columns):
    #remove columns from data.csv by column names in list_of_columns
    with open('data.csv', 'r') as file:
        f = file.read()
        
        f_list = f.split('\n')
        title = f_list[0].split(',')
        
        #find indexes of columns to remove
        indexes_to_remove = []
        for col_name in list_of_columns:
            if col_name in title:
                indexes_to_remove.append(title.index(col_name))
        
        #create new data without these columns
        f_list_new = []
        for row in f_list:
            row_split = row.split(',')
            row_new = []
            for i in range(len(row_split)):
                if i not in indexes_to_remove:
                    row_new.append(row_split[i])
            f_list_new.append(",".join(row_new))
        
        #write new data to new_data_no_columns.csv
        with open('data_no_columns.csv', 'w') as file_new:
            for i in range(len(f_list_new)):
                if i==0:
                    file_new.write(f_list_new[i])
                else:
                    file_new.write('\n'+f_list_new[i])

def remove_question_mark_quantities():
    with open('data_no_columns.csv', 'r') as file:
        f = file.read()
        
        f_list_wout_title = f.split('\n')[1:]
        
        f_list_split = []
        for i in range(len(f_list_wout_title)):
            f_list_split.append(f_list_wout_title[i].split(','))

        f_list_woutq = []
        for i in range(len(f_list_split)):
            for j in range(len(f_list_split[i])):
                if f_list_split[i][j]=='?':
                    break
            else:
                f_list_woutq.append(f_list_split[i])
                
        with open('new_data.csv', 'w') as file_noq:
            file_noq.write(f.split('\n')[0])

            f_list_wout_split = []
            for list_s in f_list_woutq:
                f_list_wout_split.append(",".join(list_s))
                
            for i in range(len(f_list_wout_split)):
                file_noq.write('\n'+f_list_wout_split[i])