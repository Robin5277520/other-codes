import os
import pandas as pd
import tensorflow as tf


dataset_path = 'dataset/train'
file_pattern = os.path.join(dataset_path, '*.tfrec')
tfrecord_files = tf.io.gfile.glob(file_pattern)
raw_dataset = tf.data.TFRecordDataset(tfrecord_files)


# for raw_record in raw_dataset.take(1):
#     example = tf.train.Example()
#     example.ParseFromString(raw_record.numpy())
#     print(example)

# 以下是加载数据返回的信息：可以看到数据内有image、id、class三种
# features {
#   feature {
#     key: "image" ...
#   }
#   feature {
#     key: "id" ...
#   }
#   feature {
#     key: "class" ...
#   }
# }


# 只显示 error，不显示 warning 和 info
import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

total_count = sum(1 for _ in tf.data.TFRecordDataset(tfrecord_files))
train_count = int(0.8 * total_count)
val_count = total_count - train_count

full_dataset = tf.data.TFRecordDataset(tfrecord_files).map(parse_fn).cache()
full_dataset = full_dataset.shuffle(total_count)

train_ds = full_dataset.take(train_count)
val_ds = full_dataset.skip(train_count)




