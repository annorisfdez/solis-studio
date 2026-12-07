
varying vec2 vUv;
void main() {

vec4 model =projectionMatrix *viewMatrix*modelMatrix *vec4(position,1.0);

  vUv =uv;
 gl_Position =model;

}
