import streamlit as st

st.header('    📚   book store     ')
st.subheader(' we have the best books 😎  ')
('---')
books= { 
  'كتاب':{'price':150,'image_url':'فن الامبالاة.jpg'} , 
    'رواية':{'price':250,'image_url':'حقل-التفاح-768x768.jpg'}
    ,'صحيح البخاري':{'price':190, 'image_url':'sahih-al-boukhari-couverture.jpg'  }
,'كتب دراسية' :{'price':700,  'image_url': ' ايلالابي.jpg'} 
 ,'تعلم_ البرمجة_ ذاتيا':{'price':500, 'image_url':' 098765.jpg'  }  }  
st.markdown('---')
st.header( 'الكتب المتوفرة')
shopping_cart={}
for item_name , data in books .items()  :
    price=data['price']
    image_url=data['image_url']
    col_img,col_dts,col_qty=st.columns(3)
    with col_img:
        try:
            st.image(image_url,width=120)
        except:st.warning('تعذر العرض')

        with col_dts:
           st.write(f'**{item_name}**')
           st.write(f'السعر:{price:.2f} pound')
        with col_qty:
            quantity=st.number_input('الكمية({item_name})',min_value=0 ,max_value=5,step=1, key=f'qty_{item_name}')
            if quantity>0:
                shopping_cart[item_name]=quantity
('---')

st.sidebar.header('     الفاتورة💰💵')


total = 0.0
if shopping_cart:
    st.sidebar .subheader ('🛒🛍️   سلة المشتريات ' )                                                    
    for item_name, quantity in shopping_cart.items():
        price = books[item_name]['price']
        item_total = price * quantity
        total = total + item_total

    st.sidebar.metric(label="المبلغ المستحق", value=total)
else :
    st. sidebar.info('يجب اختيار قطعة على الاقل لحساب الفاتورة')


 




    
