import python_avatars as pa
from IPython.display import SVG, display

avatar = pa.Avatar(
  style=pa.AvatarStyle.CIRCLE,
  hair_color=pa.HairColor.BROWN,
  background_color="#ffe135",
  skin_color=pa.SkinColor.LIGHT,
  facial_hair=pa.FacialHairType.BEARD_MEDIUM,
  clothing=pa.ClothingType.HOODIE,
  clothing_color=pa.ClothingColor.HEATHER,
  accessory=pa.AccessoryType.PRESCRIPTION_2,
  mouth=pa.MouthType.SMILE
  
)

avatar.render("avatar.svg")

display(SVG("avatar.svg"))