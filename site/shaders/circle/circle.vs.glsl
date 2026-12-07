
varying vec2 vUv;

void main() {

vec4 model =modelMatrix *vec4(position,1.0);

  vUv =uv;
 gl_Position = vec4(model.xy,0.0,1.0);

}
