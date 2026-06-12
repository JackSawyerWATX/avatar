import python_avatars as pa
from IPython.display import SVG, display

avatar = pa.Avatar(
  style=pa.AvatarStyle.CIRCLE,
  hair_color="#228B22",
  background_color="#ffe135",
)

avatar.render("avatar.svg")

display(SVG("avatar.svg"))