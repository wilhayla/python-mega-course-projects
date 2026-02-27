from django.db import models
from django.contrib.auth.models import User

STATUS = ((0, 'Draft'), (1, 'Publish'))
# Create your models here.

# Crear la clase Post, la cual sera una tabla en la base de datos db.sqlite3
# esta clase hereda la clase Model de django. Model, esta diseñada para contener campos de datos
class Post(models.Model):
    title = models.CharField(max_length=200) # title contendra un texto (CharField) con un maximo de 200 caracteres.
    content = models.TextField() # content guardara el contenido del blog y sera de tipo texto, parrafo(TedtField).
    date_created = models.DateTimeField(auto_now_add=True) # date_created, guardara la fecha y hora en que se creo el blog y los datos seran de tipo fecha(DateTimeField)
    slug = models.SlugField(max_length=200, unique=True) # slug, guardara la parte URL despues del domain. Si el domain es example.com y tu blog trata sobre perros (dogs) el slug seria example.com/dogs
    author = models.ForeignKey(to=User, on_delete=models.CASCADE) # author, guardara el autor del blog, pero obtendra ese dato de otra base de datos creada por django llamada User
                                                                  # el campo de User se creara en la interfase de administrador de django donde el creador de contenido puede seleccionar diferentes nombres de usuarios.
                                                                  # on_delete, si un usuario es borrado de la base de datos User el usuario posts sera tambien borrado. Eso es lo que hace CASCADE
    status = models.IntegerField(choices=STATUS, default=0) # status, guardara el estado del post. En la interfas del administrador sera una lista de dos opciones, draft y publish.
                                   # el creador de contenido podria elegir guardar el articulo tanto como draft(borrador) o published(publicado)
                                   # si lo guardas como draft, podrias crear una condicion de no publicar articulos que esta en modo borrador, solo los articulos que se le asignan published, son los que se publicaran.

   