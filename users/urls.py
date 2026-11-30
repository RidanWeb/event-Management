from django.urls import path
from users.views import sign_out, sign_up, signin, activate_user, admin_dashboard, assign_role, create_group, group_list


urlpatterns = [
    
    path('sign_up/', sign_up, name='sign_up'),
    path('sign_in/', signin, name='sign_in'),
    path('sign_out/', sign_out, name='logout'),
    path('activate/<int:uid>/<str:token>/', activate_user, name='activate_user'),
    path('admin/dashboard/', admin_dashboard, name='admin_dashboard'),
    path('admin/dashboard/<int:user_id>/assign_role/', assign_role, name='assign_role'),
    path('admin/dashboard/create_group/', create_group, name='create_group'),
    path('admin/dashboard/group_list/', group_list, name='group_list')

    
    
]