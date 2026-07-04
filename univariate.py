class univariate():
    def quanQual(df):
        quan = []
        qual = []
        for columnName in df.columns:
            #print(columnName)
            if(df[columnName].dtype == 'O'):
                #print("qual")
                qual.append(columnName)
            else:
                #print("quan")
                quan.append(columnName)
        return quan,qual

    
    #creating function for frequency table
    def FreqTable(ColumnName, df):
        FreqTable = pd.DataFrame(columns = ["Unique_Values", "Frequency", "Relative_Frequency", "Cumsum"])
        FreqTable["Unique_Values"] = df[ColumnName].value_counts().index
        FreqTable["Frequency"] = df[ColumnName].value_counts().values
        FreqTable["Relative_Frequency"] = (FreqTable["Frequency"] / 103)
        FreqTable["Cumsum"] = FreqTable["Relative_Frequency"].cumsum()
        return FreqTable

    # creating function for descriptive statistics
    def univariate(df,quan):
        descriptive = pd.DataFrame(index = ["mean", "median", "mode", "Q1:25%", "Q2:50%", "Q3:75%", "Q4:100%", 
                                            "99%", "IQR", "1.5rule", "Lesser", "Greater", "Min", "Max" ], columns = quan)
        for ColumnName in quan:
            descriptive[ColumnName]["mean"] = df[ColumnName].mean() 
            descriptive[ColumnName]["median"] = df[ColumnName].median()
            descriptive[ColumnName]["mode"] = df[ColumnName].mode()[0]
            descriptive[ColumnName]["Q1:25%"] = df.describe()[ColumnName]["25%"]
            descriptive[ColumnName]["Q2:50%"] = df.describe()[ColumnName]["50%"]
            descriptive[ColumnName]["Q3:75%"] = df.describe()[ColumnName]["75%"]
            descriptive[ColumnName]["Q4:100%"] = df.describe()[ColumnName]["max"]
            descriptive[ColumnName]["99%"] = np.percentile(df[ColumnName],99)
            descriptive[ColumnName]["IQR"] = descriptive[ColumnName]["Q3:75%"] - descriptive[ColumnName]["Q1:25%"]
            descriptive[ColumnName]["1.5rule"] = 1.5 * descriptive[ColumnName]["IQR"]
            descriptive[ColumnName]["Lesser"] = descriptive[ColumnName]["Q1:25%"] - descriptive[ColumnName]["1.5rule"]
            descriptive[ColumnName]["Greater"] = descriptive[ColumnName]["Q3:75%"] + descriptive[ColumnName]["1.5rule"]
            descriptive[ColumnName]["Min"] = df[ColumnName].min()
            descriptive[ColumnName]["Max"] = df[ColumnName].max()
            descriptive[ColumnName]["skewness"] = df[ColumnName].skew()
            descriptive[ColumnName]["Kurtosis"] = df[ColumnName].kurtosis()
            descriptive[ColumnName]["var"] = df[ColumnName].var()
            descriptive[ColumnName]["std"] = df[ColumnName].std()
    
    
        return descriptive


    # creating function for finding outliers
    def findOutlier(df, quan):
        Lesser = []
        Greater = []
        for ColumnName in quan:
            if(descriptive[ColumnName]["Min"] < descriptive[ColumnName]["Lesser"]):
                Lesser.append(ColumnName)
            if(descriptive[ColumnName]["Max"] > descriptive[ColumnName]["Greater"]):
                Greater.append(ColumnName)
        return Lesser, Greater


    # creating function  for replcing outlier
    def replacingOutlier(df, quan):
        for Column in Lesser:
            df[Column][df[Column] < descriptive[Column]["Lesser"]] = descriptive[Column]["Lesser"]
        for Column in Greater:
            df[Column][df[Column] > descriptive[Column]["Greater"]] = descriptive[Column]["Greater"]
        return Lesser, Greater
            
                 
            
    
    
    
    
    
    





    
            
    