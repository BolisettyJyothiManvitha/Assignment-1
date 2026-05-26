import pandas as pd

def create_sample_dataset():
    Manvitha_raw_data = {
        'CustomerID': [101, 102, 103, 104, 105],
        'Name': ['Manvitha', 'Bob Smith', 'Charlie Brown', 'Diana Prince', 'Evan Wright'],
        'Age': [29, 34, 45, 28, 52],
        'PurchaseAmount': [150.50, 89.20, 420.75, 310.00, 75.60],
        'IsPremium': [True, False, True, True, False],
        'Country': ['USA', 'Canada', 'UK', 'USA', 'Australia'],
        'NewsletterSubscribed': [True, True, False, True, False]
    }
    
    Manvitha_df = pd.DataFrame(Manvitha_raw_data)
    
    Manvitha_df['CustomerID'] = Manvitha_df['CustomerID'].astype('int64')
    Manvitha_df['Name'] = Manvitha_df['Name'].astype('object')
    Manvitha_df['Age'] = Manvitha_df['Age'].astype('int64')
    Manvitha_df['PurchaseAmount'] = Manvitha_df['PurchaseAmount'].astype('float64')
    Manvitha_df['IsPremium'] = Manvitha_df['IsPremium'].astype('bool')
    Manvitha_df['Country'] = Manvitha_df['Country'].astype('object')
    Manvitha_df['NewsletterSubscribed'] = Manvitha_df['NewsletterSubscribed'].astype('bool')
    
    return Manvitha_df

def main():
    print("=" * 80)
    print(" PANDAS ASSIGNMENT: DataFrame.select_dtypes() demonstration ".center(80, "="))
    print("=" * 80)
    
    Manvitha_df = create_sample_dataset()
    print("\n--- [Step 1: Original DataFrame] ---")
    print(Manvitha_df)
    print("\n--- DataFrame Column Information (Data Types) ---")
    print(Manvitha_df.dtypes)
    print("-" * 80)
    
    print("\n--- [Example 1: Selecting Numeric Columns Only] ---")
    print("Method Call: Manvitha_df.select_dtypes(include='number')")
    Manvitha_numeric_df = Manvitha_df.select_dtypes(include='number')
    print("\nResulting DataFrame:")
    print(Manvitha_numeric_df)
    print("\nSelected Columns Dtypes:")
    print(Manvitha_numeric_df.dtypes)
    print("-" * 80)
    
    print("\n--- [Example 2: Selecting String / Object Columns Only] ---")
    print("Method Call: Manvitha_df.select_dtypes(include='object')")
    Manvitha_object_df = Manvitha_df.select_dtypes(include='object')
    print("\nResulting DataFrame:")
    print(Manvitha_object_df)
    print("\nSelected Columns Dtypes:")
    print(Manvitha_object_df.dtypes)
    print("-" * 80)
    
    print("\n--- [Example 3: Selecting Boolean Columns Only] ---")
    print("Method Call: Manvitha_df.select_dtypes(include='bool')")
    Manvitha_boolean_df = Manvitha_df.select_dtypes(include='bool')
    print("\nResulting DataFrame:")
    print(Manvitha_boolean_df)
    print("\nSelected Columns Dtypes:")
    print(Manvitha_boolean_df.dtypes)
    print("-" * 80)
    
    print("\n--- [Example 4: Advanced - Excluding Numeric Columns] ---")
    print("Method Call: Manvitha_df.select_dtypes(exclude='number')")
    Manvitha_non_numeric_df = Manvitha_df.select_dtypes(exclude='number')
    print("\nResulting DataFrame:")
    print(Manvitha_non_numeric_df)
    print("\nSelected Columns Dtypes:")
    print(Manvitha_non_numeric_df.dtypes)
    print("=" * 80)

if __name__ == "__main__":
    main()