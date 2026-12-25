#include <stdlib.h>
#include <math.h>
// a:n×d b:m×d ; 步 (1,1)(1,2)(2,1)(1,0)(0,1) 带罚
int dtw(float*a,int n,float*b,int m,int d,float pen,int band,int*pi,int*pj,double*sc){
 size_t N=(size_t)n*m; float*D=malloc(N*4);unsigned char*B=malloc(N);
 for(size_t k=0;k<N;k++)D[k]=1e18;
 for(int i=0;i<n;i++)for(int j=0;j<m;j++){ if(abs(j-(int)((double)i*m/n))>band)continue;
  float c=0;for(int k=0;k<d;k++){float t=a[i*d+k]-b[j*d+k];c+=t*t;} c=sqrtf(c);
  float v=(i==0&&j==0)?0:1e18;int w=0;
  if(i&&j&&D[(size_t)(i-1)*m+j-1]<v){v=D[(size_t)(i-1)*m+j-1];w=0;v+=c;} // 对角记两份
  float x; if(i&&(x=D[(size_t)(i-1)*m+j]+pen)<v){v=x;w=1;}
  if(j&&(x=D[(size_t)i*m+j-1]+pen)<v){v=x;w=2;}
  D[(size_t)i*m+j]=v+c;B[(size_t)i*m+j]=w;}
 int i=n-1,j=m-1,L=0;*sc=D[N-1];while(i||j){pi[L]=i;pj[L++]=j;int w=B[(size_t)i*m+j];if(w==0){i--;j--;}else if(w==1)i--;else j--;}
 pi[L]=0;pj[L++]=0;free(D);free(B);return L;}
