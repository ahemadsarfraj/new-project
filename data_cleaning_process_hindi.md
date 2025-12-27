# Data Cleaning Process

Yeh document batata hai ki `clean_data.py` script ka use karke `Exam_Score_Prediction.csv` file ko kaise clean kiya gaya hai.

## Process ke Steps

### 1. File Read karna
- Script `csv` module ka use karke input file ko open karti hai.
- `utf-8` encoding use ki gayi hai taaki saare text characters sahi tareeke se read kiye jaa sakein.

### 2. Headers ki Safai (Cleaning Headers)
- Column ke naamo (headers) ke aage aur peeche ke extra spaces ko hata diya gaya hai.
- Saare headers ko small letters (lowercase) mein convert kar diya gaya hai taaki unhe use karna aasaan ho.

### 3. Duplicates Hatana (Removing Duplicates)
- Script check karti hai ki kya koi row pehle aa chuki hai.
- Duplicate rows ko pehchan kar hata diya jaata hai, taaki data mein sirf unique records hi bachein.

### 4. Data ko Standardize karna
- **Space Hatana (Stripping Whitespace)**: Data ke har cell se aage aur peeche ke faaltu spaces hata diye jaate hain.
- **Text Formatting**: Kuch columns jaise `Gender`, `Course`, `Internet Access`, `Study Method` wagera ke text ko lowercase mein badal diya jaata hai. Isse data mein consistency aati hai (jaise ki "Male" aur "male" ek hi maane jayenge).
- **Row Length**: Yeh ensure kiya jaata hai ki har row mein columns ki sankhya barabar ho.

### 5. Nayi File Save karna
- Saari safai hone ke baad, clean data ko ek nayi file `cleaned_Exam_Score_Prediction.csv` mein save kar diya jaata hai.
- Yeh aapki original file ko overwrite nahi karta, taaki aapka purana data safe rahe.
