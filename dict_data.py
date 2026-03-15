#from new_data.csv leave only columns named "trestbps", "chol, "thalach", "fbs", "num" and create a dictionary with these data
def create_dict_from_clean_data():
    with open('new_data.csv', 'r') as file:
        f = file.read()
        
        f_list = f.split('\n')
        title = f_list[0].split(',')
        
        #find indexes of columns to keep
        indexes_to_keep = []
        for col_name in ['trestbps', 'chol', 'thalach', 'fbs', 'num']:
            if col_name in title:
                indexes_to_keep.append(title.index(col_name))
        
        #create dictionary
        data_dict = {col_name: [] for col_name in ['trestbps', 'chol', 'thalach', 'fbs', 'num']}
        
        for row in f_list[1:]:
            row_split = row.split(',')
            for i, col_name in zip(indexes_to_keep, ['trestbps', 'chol', 'thalach', 'fbs', 'num']):
                if i < len(row_split):
                    data_dict[col_name].append(row_split[i])
    
    return data_dict