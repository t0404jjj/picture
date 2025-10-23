import streamlit as st

st.set_page_config(page_title='美食',page_icon='🍲')

images=[
    {
      'url':'https://img95.699pic.com/photo/60019/1149.jpg_wh860.jpg',
      'parm':'牛排'
    },
    {
      'url':'https://img95.699pic.com/photo/50021/5742.jpg_wh860.jpg',
      'parm':'火锅'
    },
    {
      'url':'https://img95.699pic.com/photo/60026/7288.jpg_wh860.jpg',
      'parm':'烧烤'
    },
    {
      'url':'https://p.qpic.cn/dnfbbspic/0/dnfbbs_dnfbbs_dnf_gamebbs_qq_com_forum_202103_13_143806mdewwfzpwp086pws.jpg/0',
      'parm':'牛蛙'
    },
    {
      'url': 'https://img.shetu66.com/2023/04/27/1682589877414387.jpg',
      'parm':'烤肉'
    }
]

st.subheader('相册')
if 'ind' not in st.session_state:
   st.session_state['ind']= 0

def nextImg ():
    st.session_state['ind'] = (st.session_state['ind'] - 1) % len(images)
def nextWmg ():
    st.session_state['ind'] = (st.session_state['ind'] + 1) % len(images)
    
st.image(images[st.session_state['ind']]['url'],caption=images[st.session_state['ind']]['parm'])

c1,c2=st.columns(2)
with c1:
    st.button('上一张',on_click=nextImg,use_container_width=True)
with c2:
    st.button('下一张',on_click=nextWmg,use_container_width=True)


        
        
        
       


