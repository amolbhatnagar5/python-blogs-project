from django.shortcuts import render
from django.http import JsonResponse
from .models import users,blogs
from django.utils import timezone
from django.db import connection

# Create your views here.
def main(request):
    try:

        users_recid = request.session.get("recid");
        if users_recid:
            data = blogs.objects.filter(users_recid=int(users_recid));
            if data.exists() :
                data = list(data);
                print("helo")
                return render(request,'blog_detail.html',{"data":data})
            else:
                return render(request,'blog_detail.html',{"data":[]})
        else:
            raw_sql = """
                SELECT
                    b.title,
                    b.description,
                    b.added_on,
                    b.type,
                    u.name AS username
                FROM blogs AS b
                LEFT JOIN users AS u
                ON b.users_recid = u.recid
            """

            with connection.cursor() as cursor:
                cursor.execute(raw_sql)

                columns = [col[0] for col in cursor.description]

                data = [
                    dict(zip(columns, row))
                    for row in cursor.fetchall()
                ]

            return render(request, "all_blogs.html", {"data": data})

    except Exception as e:
        print(e)
        return render(request, "all_blogs.html", {
            "data": [],
            "error": str(e)
        })

def signup(request):
    return render(request,'signup.html')

def submit_signup(request):

    if request.method == "POST":
        try:
            name = request.POST.get("name");
            username = request.POST.get("username");
            email = request.POST.get("email");
            password = request.POST.get("password");
            added_on = timezone.localtime().strftime('%Y-%m-%d %H:%M:%S')

            users.objects.create(
                name=name,
                username=username,
                email=email,
                password=password,
                added_on=added_on
            )

            return JsonResponse({"status":"true","msg":"signup successfully....!"})
        except Exception as e :
           return JsonResponse({"status":"false","msg":"Error while signup "+str(e)}) 
       

    return JsonResponse({"status":"false","msg":"Invalid entries"})

def login(request):
    return render(request,'login.html')

def submit_login(request):
    try:
        if request.method == "POST":
           username = request.POST.get("username");
           password = request.POST.get("password");
           data  = users.objects.filter(username=username,password=password).values('email','username','name','recid')
           
           if data.count() > 0:
                data  = list(data)[0]; 
                request.session["email"] = data["email"];
                request.session["username"] = data["username"];
                request.session["name"] = data["name"];
                request.session["recid"] = data["recid"];
                request.session.set_expiry(600)
                return JsonResponse({"status":"true","msg":"Login successfully"});
           else :
               return JsonResponse({"status":"false","msg":"Invalid login details"});
    except Exception as e:
        return JsonResponse({"status":"false","msg":"Error While Login "+str(e)});
    return JsonResponse({"status":"false","msg":"Invalid enteries"});

def add_blog(request):
    return JsonResponse({
        "status":"false",
        "msg":"Invalid enteries"
    })

def submit_blog(request):
    try:
        if request.method == "POST":
            users_recid = request.POST.get("recid");
            title       = request.POST.get("title");
            type        = request.POST.get("type");
            description = request.POST.get("description");
            added_on = timezone.localtime().strftime('%Y-%m-%d %H:%M:%S')
            blogs.objects.create(
                users_recid=users_recid,
                title=title,
                type=type,
                description=description,
                added_on=added_on
            );

            return JsonResponse({
                "status":"true",
                "msg":"Blog added successfully....!"
            })

        else:
            return JsonResponse({
                "status":"false",
                "msg":"Invalid enteries"
            })


    except Exception as e:
        return JsonResponse({
            "status":"false",
            "msg":e
        })   

def logout(request):
    request.session.flush()
    return render(request,'login.html',{"msg":"Logout successfully......!"})


def blog_detail(request):
    try:
        users_recid = request.session.get("recid");
        print(users_recid)
        data = blogs.objects.filter(users_recid=users_recid);
        if data.count() > 0:
            data = list(data);
            print(data)
            return render(request,'blog_detail.html',{"data":data})
        else:
           
            return render(request,'blog_detail.html',{"data":[]})
    
    except Exception as e:
        return render(request,'blog_detail.html',{"data":data,"error":e})



def submit_edit_blog(request):
    try:
      if request.method == "POST":
          recid       = request.POST.get("blog_recid");
          title       = request.POST.get("title");
          type        = request.POST.get("type");
          description = request.POST.get("description");

          blogs.objects.filter(recid=recid).update(
              title=title,
              type=type,
              description=description
          )

          return JsonResponse({
                "status":"true",
                "msg":"Blog details changed successfully....!"
          });
      
      else:
            return JsonResponse({
                "status":"false",
                "msg":"Invalid enteries"
            })
        
    except Exception as e:
    
      return JsonResponse({
                "status":"false",
                "msg":e
      })   


def delete_blog(request):
    try:
        if request.method == "GET":
            recid = request.GET.get("recid");
            data = blogs.objects.filter(recid=recid)

            if data.count() > 0:
                data.delete()
                return JsonResponse({
                    "status":"true",
                    "msg":"Blog deleted successfully........!"
                })

            else:    

                return JsonResponse({
                    "status":"false",
                    "msg":"No blog found..!"
                })

        else :
            return JsonResponse({
                "status":"false",
                "msg":e
            })
    except Exception as e:
        return JsonResponse({
            "status":"false",
            "msg":e
        })
    

def get_all_blogs(request):
    try:
        raw_sql = """
            SELECT
                b.title,
                b.description,
                b.added_on,
                b.type,
                u.name AS username
            FROM blogs AS b
            LEFT JOIN users AS u
            ON b.users_recid = u.recid
        """

        with connection.cursor() as cursor:
            cursor.execute(raw_sql)

            columns = [col[0] for col in cursor.description]

            data = [
                dict(zip(columns, row))
                for row in cursor.fetchall()
            ]

     
        return render(request, "all_blogs.html", {"data": data})

    except Exception as e:
        print(e)
        return render(request, "all_blogs.html", {
            "data": [],
            "error": str(e)
        })
