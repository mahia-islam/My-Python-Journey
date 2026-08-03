# Understanding Tensors: From Mathematical Theory to Computational Logic
# Inspired by my "Tensor Analysis" coursework.
# Goal: Representing multi-dimensional data, the foundation of Deep Learning.


def tensor_demo():
  # A Scalar ( Rank 0 Tensor)
  scalar_val = 5
  # A Vector (Rank 1 Tensor)
  vector_data = [1, 2, 3]
  # A Matrix (Rank 2 Tensor)
  matrix_data = [
    [1 , 2],
    [3 , 4]
  ]
  print(f"Scalar Value:{scalar_val}")
  print(f"Vector (Rank 1):{vector_data}")
  print(f"Matrix (Rank 2):")
  for row in matrix_data:
    print(row)


# Concept: In Deep Learning, images are Rank 3 Tensors (Height, Width, Channels)
print("\nNext step: Applying Tensor transformations to Image Processing.")
if __name__ == "__main__":
     tensor_demo()
  
